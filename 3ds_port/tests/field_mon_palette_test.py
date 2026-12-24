#!/usr/bin/env python3
"""The mon a field move shows, with every sprite palette of the field taken
(patch 0120): its colours come from an ext palette and nobody else's palette is
freed after it. Runs the patched sources of a prepared tree (--tree)."""
from pathlib import Path
import argparse
import os
import subprocess
import tempfile

HERE = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--tree", type=Path, default=HERE.parent)
args = parser.parse_args()
pics = (args.tree / "src/trainer_pokemon_sprites.c").read_text(encoding="utf-8")
sprite = (args.tree / "src/sprite.c").read_text(encoding="utf-8")


def function(text, start):
    begin = text.index(start + "\n{")
    return text[begin:text.index("\n}\n", begin) + 3] + "\n"


SOURCE = r'''
#include <stdio.h>
#include <string.h>
#define PLATFORM_3DS 1
#define TAG_NONE 0xFFFF
#define TRUE 1
#define FALSE 0
#define PLTT_ID(n) ((n) * 16)
#define PLTT_EXT_ID(n) (0x200 + PLTT_ID(n))
#define OBJ_PLTT_ID(n) (0x100 + PLTT_ID(n))
#define OBJ_PLTT_OFFSET 0x100
enum { MAX_SPRITES = 8, PLTT_EXT_COUNT = 16, PICS_COUNT = 2, PLTT_SIZE_4BPP = 32 };
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned u32; typedef unsigned char bool8;
struct SpritePalette { const u16 *data; u16 tag; };
struct CompressedSpritePalette { const u32 *data; u16 tag; };
struct SpriteFrameImage { int x; };
struct Sprite { struct { u8 paletteNum; } oam; } gSprites[MAX_SPRITES + 1];
static struct { u8 *frames; struct SpriteFrameImage *images; u16 paletteTag; u8 spriteId, active; } sSpritePics[PICS_COUNT];
#define sDummyPicData sSpritePics[1]
static struct { u16 paletteTag; } sCreatingSpriteTemplate;
static struct CompressedSpritePalette gTrainerFrontPicPaletteTable[1], sMon = {NULL, 289};
static u16 sSpritePaletteTags[16], sSpritePaletteExtTags[PLTT_EXT_COUNT], sColours[0x300];
static u8 gReservedSpritePaletteCount = 12, sSpriteExtPalettes[MAX_SPRITES + 1], gDecompressionBuffer[64]; static u32 gPlttExtInUse;
static const struct CompressedSpritePalette *GetMonSpritePalStructFromOtIdPersonality(u16 s, u32 o, u32 p) { (void)s; (void)o; (void)p; return &sMon; }
static const u32 *GetMonSpritePalFromSpeciesAndPersonality(u16 s, u32 o, u32 p) { (void)s; (void)o; (void)p; return NULL; }
static void LoadCompressedPalette(const u32 *d, u16 o, u16 n) { (void)d; (void)o; (void)n; }
static void DestroySprite(struct Sprite *s) { sSpriteExtPalettes[s - gSprites] = 0; }
static void Free(void *p) { (void)p; }
static void DoLoadSpritePalette(const u16 *d, u16 o) { memcpy(sColours + OBJ_PLTT_OFFSET + o, d, 32); }
static u8 AllocSpritePaletteExt(u16 tag);
''' + "".join(function(sprite, s) for s in (
    "u8 IndexOfSpritePaletteTag(u16 tag)", "u8 IndexOfSpritePaletteExtTag(u16 tag)", "u16 GetSpritePaletteTagByPaletteNum(u8 paletteNum)",
    "u8 LoadSpritePalette(const struct SpritePalette *palette)", "void FreeSpritePaletteByTag(u16 tag)",
    "u8 LoadSpritePaletteExt(const struct SpritePalette *palette)")) + "static " + function(sprite, "u8 AllocSpritePaletteExt(u16 tag)") + "".join(
    function(sprite, s) for s in ("void SetSpriteExtPalette(struct Sprite *sprite, u8 extPalette)", "u8 GetSpriteExtPalette(const struct Sprite *sprite)")) + r'''
static void LoadCompressedSpritePalette(const struct CompressedSpritePalette *src)
{
    struct SpritePalette dest = {(void *)gDecompressionBuffer, src->tag};
    memset(gDecompressionBuffer, 0x35, sizeof(gDecompressionBuffer)); LoadSpritePalette(&dest);
}
''' + function(pics, "static void LoadPicPaletteByTagOrSlot(u16 species, u32 otId, u32 personality, u8 paletteSlot, u16 paletteTag, bool8 isTrainer)") + function(
    pics, "static u16 FreeAndDestroyPicSpriteInternal(u16 spriteId)") + r'''
static int sBad;
#define CHECK(x) do { if (!(x)) { ++sBad; printf("line %d: %s\n", __LINE__, #x); } } while (0)
/* The colour the mon is drawn with, made as CreateSpriteAt does, then freed. */
static u16 Show(void)
{
    u16 colour; u8 ext;
    LoadPicPaletteByTagOrSlot(289, 0, 0, 0, 289, FALSE);
    gSprites[3].oam.paletteNum = IndexOfSpritePaletteTag(289) & 15;
    if (IndexOfSpritePaletteTag(289) == 0xFF) SetSpriteExtPalette(&gSprites[3], IndexOfSpritePaletteExtTag(289));
    ext = GetSpriteExtPalette(&gSprites[3]);
    colour = sColours[ext != 0xFF ? PLTT_EXT_ID(ext) : OBJ_PLTT_ID(gSprites[3].oam.paletteNum)];
    sSpritePics[0].paletteTag = 289; sSpritePics[0].spriteId = 3; sSpritePics[1].paletteTag = TAG_NONE;
    FreeAndDestroyPicSpriteInternal(3);
    return colour;
}
int main(void)
{
    for (int i = 0; i < 16; i++) sSpritePaletteTags[i] = TAG_NONE;
    sSpritePaletteTags[12] = 0x1200; sSpritePaletteTags[13] = 0x1201; sSpritePaletteTags[14] = 0x1005;
    CHECK(Show() == 0x3535 && gPlttExtInUse == 0 && sSpritePaletteTags[15] == TAG_NONE);     /* one left, as in the original */
    sSpritePaletteTags[15] = 0x1004; memset(sColours, 0, sizeof(sColours));
    CHECK(Show() == 0x3535 && gPlttExtInUse == 0 && sSpritePaletteTags[15] == 0x1004);       /* none left */
    return sBad != 0;
}
'''
with tempfile.TemporaryDirectory() as tmp:
    c, exe = Path(tmp) / "t.c", Path(tmp) / "t.exe"
    c.write_text(SOURCE, encoding="utf-8")
    subprocess.run([os.environ.get("CC", "gcc"), "-std=gnu11", "-Wall", "-Wno-unused-function", "-Werror=implicit-function-declaration", str(c), "-o", str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
print("field mon palette: ok")

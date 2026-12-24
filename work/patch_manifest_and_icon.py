import os
import struct
import sys
import zipfile
from PIL import Image

BASE_APK = r"C:\Users\User\Desktop\Projects\uninsta\work\base461.apk"
ICON_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "just_instagram_icon.jpg")
OUT_DIR = r"C:\Users\User\Desktop\Projects\uninsta\work\cloned_assets"

APP_LABEL = "Just Instagram"
APP_LABEL_RES_ID = 0x7F130009
NEW_PKG = "com.instagram.uninsta"

AUTHORITIES_TO_REWRITE = {
    "com.facebook.pages.app.ig4work.tokenhandoff",
    "com.instagram.android.androidx-startup",
    "com.instagram.android.baselcontext",
    "com.instagram.android.baselhandoff",
    "com.instagram.android.contentprovider.users.loggedinusers",
    "com.instagram.android.firebaseinitprovider",
    "com.instagram.android.hatch.chat.files",
    "com.instagram.android.hatch.files",
    "com.instagram.android.provider.AccessLibraryContentProvider",
    "com.instagram.android.provider.phoneid",
    "com.instagram.android.provider.phoneid_lite",
    "com.instagram.android.securefileprovider",
    "com.instagram.barcelonaig.deferreddeeplink.TixuDeferredDeeplinkProvider",
    "com.instagram.barcelonaig.tixu.directtransfer.TixuDirectTransferProvider",
    "com.instagram.contentprovider.DeferredCurrentUserProvider",
    "com.instagram.contentprovider.DeferredDeeplinkProvider",
    "com.instagram.contentprovider.FamilyAppsUserValuesProvider",
    "com.instagram.contentprovider.InstallReferrerProvider",
    "com.instagram.creation.drafts.contentprovider.ClipsDraftProvider",
    "com.instagram.fileprovider",
    "com.instagram.foabackuptoken.FoaBackupTokenProvider",
    "com.instagram.growth.xav.fifudeferreddeeplink.FifuDeferredDeeplinkProvider",
    "com.instagram.liteprovider.FirstPartyUserValuesLiteProviderV2",
    "com.instagram.liteprovider.usdid.UsdidValuesProvider",
    "com.instagram.quicksnap.seenstate",
    "com.oplus.keyguard.affordance.provider",
}

PERMISSIONS_TO_REWRITE = {
    "com.instagram.android.permission.SYSTEM_ONLY": f"{NEW_PKG}.permission.SYSTEM_ONLY",
    "com.instagram.android.permission.CROSS_PROCESS_BROADCAST_MANAGER": f"{NEW_PKG}.permission.CROSS_PROCESS_BROADCAST_MANAGER",
    "com.instagram.android.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION": f"{NEW_PKG}.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION",
}

AUTHORITY_REPLACEMENTS = {}
for auth in AUTHORITIES_TO_REWRITE:
    if auth.startswith("com.instagram.android."):
        AUTHORITY_REPLACEMENTS[auth] = NEW_PKG + auth[len("com.instagram.android"):]
    else:
        AUTHORITY_REPLACEMENTS[auth] = "com.uninsta." + auth


def read_len_utf8(buf, pos):
    b = buf[pos]
    pos += 1
    if b & 0x80:
        b2 = buf[pos]
        pos += 1
        return ((b & 0x7F) << 8) | b2, pos
    return b, pos


def write_len_utf8(val):
    if val >= 0x80:
        return bytes([0x80 | ((val >> 8) & 0x7F), val & 0xFF])
    return bytes([val])


def read_len_utf16(buf, pos):
    v = struct.unpack_from("<H", buf, pos)[0]
    pos += 2
    if v & 0x8000:
        v2 = struct.unpack_from("<H", buf, pos)[0]
        pos += 2
        return ((v & 0x7FFF) << 16) | v2, pos
    return v, pos


def write_len_utf16(val):
    if val >= 0x8000:
        return struct.pack("<HH", 0x8000 | ((val >> 16) & 0x7FFF), val & 0xFFFF)
    return struct.pack("<H", val)


def patch_axml(data: bytes, rename_pkg: bool = False) -> bytes:
    xml_type, xml_hdr_size, _ = struct.unpack_from("<HHI", data, 0)
    assert xml_type == 0x0003 and xml_hdr_size == 8

    sp_off = 8
    sp_type, sp_hdr_size, sp_chunk_size = struct.unpack_from("<HHI", data, sp_off)
    assert sp_type == 0x0001 and sp_hdr_size == 0x1C

    string_count, style_count, flags, strings_start, styles_start = struct.unpack_from("<IIIII", data, sp_off + 8)
    is_utf8 = bool(flags & 0x100)

    offsets_base = sp_off + sp_hdr_size
    string_offsets = list(struct.unpack_from(f"<{string_count}I", data, offsets_base))
    style_offsets = list(struct.unpack_from(f"<{style_count}I", data, offsets_base + 4 * string_count))

    strings_abs_base = sp_off + strings_start
    strings = []
    for off in string_offsets:
        p = strings_abs_base + off
        if is_utf8:
            _, p = read_len_utf8(data, p)
            byte_len, p = read_len_utf8(data, p)
            s = data[p:p + byte_len].decode("utf-8", errors="surrogatepass")
        else:
            char_len, p = read_len_utf16(data, p)
            s = data[p:p + char_len * 2].decode("utf-16-le", errors="surrogatepass")
        strings.append(s)

    def ensure_string(val: str) -> int:
        try:
            return strings.index(val)
        except ValueError:
            strings.append(val)
            return len(strings) - 1

    # Walk XML chunks after StringPool and update ONLY the targeted attributes.
    rest = bytearray(data[sp_off + sp_chunk_size:])
    pos = 0
    patched_attrs = 0
    patched_labels = 0
    while pos + 8 <= len(rest):
        ctype, chdr_size, csize = struct.unpack_from("<HHI", rest, pos)
        if ctype == 0x0102:  # RES_XML_START_ELEMENT_TYPE
            # Header (16) + lineNumber/comment (8) -> element fields at pos + 16
            name_idx = struct.unpack_from("<I", rest, pos + 20)[0]
            attr_start, attr_size, attr_count = struct.unpack_from("<HHH", rest, pos + 24)
            elem_name = strings[name_idx] if name_idx < len(strings) else ""
            attrs_base = pos + 16 + attr_start
            for i in range(attr_count):
                aoff = attrs_base + i * attr_size
                _, aname_idx, araw_idx, _, _, adata_type, adata = struct.unpack_from("<IIIHBBI", rest, aoff)
                aname = strings[aname_idx] if aname_idx < len(strings) else ""

                if aname == "label" and adata_type == 0x01 and adata == APP_LABEL_RES_ID:
                    label_idx = ensure_string(APP_LABEL)
                    struct.pack_into("<I", rest, aoff + 8, label_idx)
                    struct.pack_into("<B", rest, aoff + 15, 0x03)  # TYPE_STRING
                    struct.pack_into("<I", rest, aoff + 16, label_idx)
                    patched_labels += 1
                    continue

                if not rename_pkg or adata_type != 0x03 or araw_idx >= len(strings):
                    continue
                aval = strings[araw_idx]
                new_val = None
                if elem_name == "manifest" and aname == "package" and aval == "com.instagram.android":
                    new_val = NEW_PKG
                elif elem_name == "provider" and aname == "authorities" and aval in AUTHORITY_REPLACEMENTS:
                    new_val = AUTHORITY_REPLACEMENTS[aval]
                elif elem_name in ("permission", "uses-permission") and aname == "name" and aval in PERMISSIONS_TO_REWRITE:
                    new_val = PERMISSIONS_TO_REWRITE[aval]
                elif aname == "permission" and aval in PERMISSIONS_TO_REWRITE:
                    new_val = PERMISSIONS_TO_REWRITE[aval]
                elif elem_name == "category" and aname == "name" and aval == "com.instagram.android":
                    new_val = NEW_PKG

                if new_val is not None:
                    new_idx = ensure_string(new_val)
                    struct.pack_into("<I", rest, aoff + 8, new_idx)
                    struct.pack_into("<I", rest, aoff + 16, new_idx)
                    patched_attrs += 1
        pos += csize

    print(f"Patched {patched_labels} label attrs and {patched_attrs} pkg attrs (added {len(strings) - string_count} strings)")

    new_str_buf = bytearray()
    new_str_offsets = []
    for s in strings:
        new_str_offsets.append(len(new_str_buf))
        if is_utf8:
            enc = s.encode("utf-8", errors="surrogatepass")
            new_str_buf += write_len_utf8(len(s))
            new_str_buf += write_len_utf8(len(enc))
            new_str_buf += enc
            new_str_buf += b"\x00"
        else:
            enc = s.encode("utf-16-le", errors="surrogatepass")
            new_str_buf += write_len_utf16(len(s))
            new_str_buf += enc
            new_str_buf += b"\x00\x00"

    while len(new_str_buf) % 4 != 0:
        new_str_buf += b"\x00"

    styles_bytes = b""
    if style_count > 0:
        styles_abs_base = sp_off + styles_start
        styles_bytes = data[styles_abs_base:sp_off + sp_chunk_size]

    new_string_count = len(strings)
    new_strings_start = sp_hdr_size + 4 * new_string_count + 4 * style_count
    new_styles_start = (new_strings_start + len(new_str_buf)) if style_count > 0 else 0
    new_sp_chunk_size = new_strings_start + len(new_str_buf) + len(styles_bytes)

    new_sp = bytearray()
    new_sp += struct.pack("<HHI", sp_type, sp_hdr_size, new_sp_chunk_size)
    new_sp += struct.pack("<IIIII", new_string_count, style_count, flags, new_strings_start, new_styles_start)
    new_sp += struct.pack(f"<{new_string_count}I", *new_str_offsets)
    if style_count > 0:
        new_sp += struct.pack(f"<{style_count}I", *style_offsets)
    new_sp += new_str_buf
    new_sp += styles_bytes

    new_file_size = 8 + len(new_sp) + len(rest)
    return struct.pack("<HHI", xml_type, xml_hdr_size, new_file_size) + bytes(new_sp) + bytes(rest)


def make_icons():
    src = Image.open(ICON_SRC).convert("RGBA")

    b6b = src.resize((72, 72), Image.Resampling.LANCZOS)
    b6b.save(os.path.join(OUT_DIR, "b6b.png"), format="PNG", optimize=True)

    khs = Image.new("RGBA", (162, 162), (0, 0, 0, 255))
    khs.save(os.path.join(OUT_DIR, "khs.png"), format="PNG", optimize=True)

    kht = src.resize((162, 162), Image.Resampling.LANCZOS)
    kht.save(os.path.join(OUT_DIR, "kht.png"), format="PNG", optimize=True)
    print("Generated b6b.png (72x72), khs.png (162x162), kht.png (162x162)")


def main():
    rename_pkg = "--rename-pkg" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    with zipfile.ZipFile(BASE_APK, "r") as z:
        manifest_bytes = z.read("AndroidManifest.xml")
    patched_manifest = patch_axml(manifest_bytes, rename_pkg=rename_pkg)
    with open(os.path.join(OUT_DIR, "AndroidManifest.xml"), "wb") as f:
        f.write(patched_manifest)
    make_icons()


if __name__ == "__main__":
    main()

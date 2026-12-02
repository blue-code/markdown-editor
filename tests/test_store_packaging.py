import os
import tempfile
import unittest
import xml.etree.ElementTree as ET

from PIL import Image

from app_version import APP_VERSION
from store_packaging import (
    LOGO_SPECS,
    PRI_CONFIG_PATH,
    UNPLATED_ALTFORMS,
    UNPLATED_TARGET_SIZES,
    pri_source_dir,
    StoreIdentity,
    generate_logos,
    render_manifest,
    stage_package,
    to_msix_version,
)

FOUNDATION_NS = "{http://schemas.microsoft.com/appx/manifest/foundation/windows10}"
UAP_NS = "{http://schemas.microsoft.com/appx/manifest/uap/windows10}"


def sample_identity(**overrides):
    values = dict(
        identity_name="12345Kent.NebulaNote",
        publisher="CN=A1B2C3D4-0000-1111-2222-333344445555",
        publisher_display_name="Kent & Co",
        display_name="Nebula Note",
        description="마크다운 에디터",
    )
    values.update(overrides)
    return StoreIdentity(**values)


class MsixVersionTests(unittest.TestCase):
    def test_semver_gets_zero_revision(self):
        self.assertEqual(to_msix_version("1.2.0"), "1.2.0.0")

    def test_app_version_is_convertible(self):
        self.assertTrue(to_msix_version(APP_VERSION).endswith(".0"))

    def test_rejects_non_numeric_version(self):
        with self.assertRaises(ValueError):
            to_msix_version("1.2.0-beta")

    def test_rejects_wrong_part_count(self):
        with self.assertRaises(ValueError):
            to_msix_version("1.2")

    def test_rejects_part_over_uint16(self):
        with self.assertRaises(ValueError):
            to_msix_version("1.65536.0")


class StoreIdentityTests(unittest.TestCase):
    def test_placeholder_values_are_rejected(self):
        identity = sample_identity(identity_name="REPLACE_WITH_PARTNER_CENTER_VALUE")
        with self.assertRaises(ValueError):
            identity.validate()

    def test_publisher_must_start_with_cn(self):
        with self.assertRaises(ValueError):
            sample_identity(publisher="A1B2C3D4").validate()

    def test_from_json_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "identity.json")
            with open(path, "w", encoding="utf-8") as f:
                f.write(
                    '{"identity_name": "1.Kent", "publisher": "CN=X", '
                    '"publisher_display_name": "Kent", "display_name": "N", '
                    '"description": "d"}'
                )
            identity = StoreIdentity.from_json_file(path)
        self.assertEqual(identity.identity_name, "1.Kent")


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.xml = render_manifest(sample_identity(), "1.2.0")
        self.root = ET.fromstring(self.xml)

    def test_identity_fields(self):
        node = self.root.find(f"{FOUNDATION_NS}Identity")
        self.assertEqual(node.get("Name"), "12345Kent.NebulaNote")
        self.assertEqual(node.get("Publisher"), "CN=A1B2C3D4-0000-1111-2222-333344445555")
        self.assertEqual(node.get("Version"), "1.2.0.0")

    def test_special_characters_are_escaped(self):
        name = self.root.find(f"{FOUNDATION_NS}Properties/{FOUNDATION_NS}PublisherDisplayName")
        self.assertEqual(name.text, "Kent & Co")

    def test_markdown_file_association(self):
        types = [t.text for t in self.root.iter(f"{UAP_NS}FileType")]
        self.assertEqual(types, [".md", ".markdown"])

    def test_declares_every_ui_language_with_english_first(self):
        # 스토어 목록의 지원 언어 표시가 이 선언에서 나온다 — UI 언어와 어긋나면 검색·필터에서 빠진다
        langs = [r.get("Language") for r in self.root.iter(f"{FOUNDATION_NS}Resource")]
        self.assertEqual(langs[0], "en-US")
        self.assertEqual({lang.split("-")[0] for lang in langs}, {"en", "ko", "ja", "zh"})

    def test_every_referenced_logo_is_generated(self):
        generated = {f"Assets\\{spec.filename}" for spec in LOGO_SPECS}
        for attr in ("Square150x150Logo", "Square44x44Logo", "Wide310x150Logo"):
            node = next(n for n in self.root.iter() if n.get(attr))
            self.assertIn(node.get(attr), generated)


class LogoAndStageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.src = os.path.join(self.tmp.name, "icon.png")
        Image.new("RGBA", (256, 256), (255, 0, 0, 255)).save(self.src)

    def tearDown(self):
        self.tmp.cleanup()

    def test_logos_have_exact_sizes(self):
        out = os.path.join(self.tmp.name, "Assets")
        generate_logos(self.src, out)
        for spec in LOGO_SPECS:
            with Image.open(os.path.join(out, spec.filename)) as img:
                self.assertEqual(img.size, (spec.width, spec.height))

    def test_stage_package_layout(self):
        dist = os.path.join(self.tmp.name, "dist")
        os.makedirs(os.path.join(dist, "_internal"))
        with open(os.path.join(dist, "Nebula Note.exe"), "wb") as f:
            f.write(b"MZ")
        stage = os.path.join(self.tmp.name, "stage")

        stage_package(dist, stage, sample_identity(), "1.2.0", self.src)

        self.assertTrue(os.path.isfile(os.path.join(stage, "Nebula Note.exe")))
        self.assertTrue(os.path.isdir(os.path.join(stage, "_internal")))
        self.assertTrue(os.path.isfile(os.path.join(stage, "AppxManifest.xml")))
        self.assertTrue(os.path.isfile(os.path.join(stage, "Assets", "StoreLogo.png")))

    def test_taskbar_icons_exist_for_every_target_size_and_altform(self):
        # 셸은 plated(접미사 없음)를 BackgroundColor 판 위에 얹는다. transparent 이면 그 판이 사용자 강조색이 되므로
        # 작업 표시줄이 판 없이 그리도록 unplated·lightunplated 를 크기마다 둔다
        out = os.path.join(self.tmp.name, "Assets")
        generate_logos(self.src, out)
        for size in UNPLATED_TARGET_SIZES:
            for suffix in UNPLATED_ALTFORMS:
                path = os.path.join(out, f"Square44x44Logo.targetsize-{size}{suffix}.png")
                with Image.open(path) as img:
                    self.assertEqual(img.size, (size, size))
                    self.assertEqual(img.mode, "RGBA")

    def test_unplated_altforms_cover_dark_and_light_taskbar(self):
        self.assertIn("_altform-unplated", UNPLATED_ALTFORMS)
        self.assertIn("_altform-lightunplated", UNPLATED_ALTFORMS)
        self.assertEqual(set(UNPLATED_TARGET_SIZES), {16, 24, 32, 48, 256})

    def test_taskbar_icon_keeps_transparency(self):
        # 투명 여백을 채우면 판을 없앤 의미가 없다
        transparent_src = os.path.join(self.tmp.name, "dot.png")
        img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
        img.paste((255, 0, 0, 255), (96, 96, 160, 160))
        img.save(transparent_src)
        out = os.path.join(self.tmp.name, "Assets")
        generate_logos(transparent_src, out)
        with Image.open(os.path.join(out, "Square44x44Logo.targetsize-48_altform-unplated.png")) as icon:
            self.assertEqual(icon.getpixel((0, 0))[3], 0)
            self.assertEqual(icon.getpixel((24, 24))[3], 255)

    def test_pri_source_contains_only_assets(self):
        # 레이아웃 전체(_internal 의 Qt 번역 폴더 등)를 색인하면 언어 한정자로 오인돼 PRI 만 커진다
        dist = os.path.join(self.tmp.name, "dist")
        os.makedirs(os.path.join(dist, "_internal", "translations", "ko"))
        with open(os.path.join(dist, "Nebula Note.exe"), "wb") as f:
            f.write(b"MZ")
        stage = os.path.join(self.tmp.name, "stage")
        stage_package(dist, stage, sample_identity(), "1.2.0", self.src)

        pri_src = pri_source_dir(stage, os.path.join(self.tmp.name, "pri_src"))

        self.assertEqual(os.listdir(pri_src), ["Assets"])
        self.assertTrue(os.path.isfile(os.path.join(pri_src, "Assets", "Square44x44Logo.targetsize-16_altform-unplated.png")))

    def test_pri_config_is_valid_xml_with_target_size_default(self):
        root = ET.parse(PRI_CONFIG_PATH).getroot()
        qualifiers = {q.get("name"): q.get("value") for q in root.iter("qualifier")}
        self.assertEqual(qualifiers["AlternateForm"], "")
        self.assertIn("TargetSize", qualifiers)

    def test_stage_requires_executable(self):
        dist = os.path.join(self.tmp.name, "empty_dist")
        os.makedirs(dist)
        with self.assertRaises(FileNotFoundError):
            stage_package(dist, os.path.join(self.tmp.name, "s"), sample_identity(), "1.2.0", self.src)


if __name__ == "__main__":
    unittest.main()

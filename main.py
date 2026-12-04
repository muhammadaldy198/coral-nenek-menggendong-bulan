import os
from pathlib import Path

# Nenek Lastri takut gelap; bulan yang jatuh pun takut gelap.
# Satu gendongan kain jarik menerangi jalan pulang keduanya.
# Tangga bambu patah di anak tangga terakhir; bulan melompat pulang.

STORY = (
    "Sejak Kakek meninggal, Nenek Lastri tidur dengan lampu minyak menyala; "
    "ia takut gelap, tapi malu mengakuinya. Pada malam minyaknya habis, bulan "
    "jatuh ke sawah di belakang rumahnya. Nenek menemukannya sebesar tampah, "
    "menggigil di lumpur, cahayanya redup. \"Aku juga takut gelap,\" bisik "
    "bulan. Nenek menggendongnya dengan kain jarik, seperti dulu menggendong "
    "anak-anaknya, lalu menyuapinya bubur sumsum dan menyanyikan tembang "
    "pelan sampai bulan tertidur di dipan.\n\n"
    "Tengah malam bulan terbangun: \"Kalau aku tidak kembali, siapa yang "
    "menerangi jalan pulang orang?\" Nenek menggendongnya ke bukit dan "
    "memanjat tangga bambu selangkah demi selangkah, lututnya bergetar. Di "
    "anak tangga terakhir, bambu itu patah—dan bulan melompat dari "
    "gendongannya ke langit, bersinar paling terang malam itu. Nenek turun "
    "perlahan, pulang sendiri melewati pematang yang gelap. Ia tidak takut "
    "lagi: kain jariknya tetap bercahaya, cukup untuk menerangi langkahnya "
    "sampai pintu rumah."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()

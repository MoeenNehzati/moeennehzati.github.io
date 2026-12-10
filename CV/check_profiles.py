"""Verify that new bibliography entries reach every CV without profile edits."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def check(source):
    with tempfile.TemporaryDirectory(prefix="cv-profiles-") as temporary:
        root = Path(temporary)
        cv = root / "CV"
        shutil.copytree(source, cv, ignore=shutil.ignore_patterns("_build", "__pycache__"))
        bib = root / "_bibliography"
        bib.mkdir()
        original = (source.parent / "_bibliography/papers.bib").read_text()
        (bib / "papers.bib").write_text(original + r'''
@article{profilecheckpaper,
  title={ProfilePaperSentinel}, author={Example, Person}, year={2099},
  keywords={published}, url={https://example.com/paper}
}
@software{profilechecksoftware,
  title={ProfileSoftwareSentinel}, note={SharedContentSentinel},
  url={https://example.com/software}
}
''')
        with (root / "build.log").open("w") as log:
            result = subprocess.run(["make", "-j5"], cwd=cv, stdout=log, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError((root / "build.log").read_text()[-8000:])
        general_keys = None
        texts = {}
        names = [f"{prefix}-{path.stem}" for prefix in ("full-time", "part-time") for path in source.glob("cv*.tex")]
        assert {path.stem for path in (cv / "_build").glob("*.pdf")} == set(names), "Missing or unexpected CV outputs"
        assert all(path.name.startswith(("full-time-", "part-time-")) for path in (cv / "_build").iterdir()), "Unprefixed build artifacts"
        for name in names:
            text = subprocess.check_output(["pdftotext", "-layout", str(cv / "_build" / (name + ".pdf")), "-"], text=True)
            # Graduation notes can move page breaks, so compare content without footers.
            texts[name] = " ".join(line.strip() for line in text.splitlines() if "Moeen.Nehzati@nyu.edu" not in line)
            texts[name] = " ".join(texts[name].split())
            if name.startswith("full-time-"):
                assert "2022–2027" in text and "Expected graduation: Spring 2027" in text, name
                assert "2022–2028" not in text, name
            else:
                assert "2022–2028" in text and "Spring 2027" not in text, name
            for marker in ("ProfilePaperSentinel", "ProfileSoftwareSentinel", "SharedContentSentinel"):
                assert text.count(marker) == 1, (name, marker)
            bbl = (cv / "_build" / (name + ".bbl")).read_text()
            keys = set(re.findall(r"\\entry\{([^}]+)\}", bbl))
            if general_keys is None:
                general_keys = keys
            assert keys == general_keys, (name, "bibliography entries differ")
            assert text.index("ProfilePaperSentinel") < text.index("Preprints"), name
            assert text.index("Software") < text.index("ProfileSoftwareSentinel"), name
        for name in names:
            if name.startswith("full-time-"):
                normalized = texts[name].replace("2022–2027", "2022–2028").replace("Expected graduation: Spring 2027 ", "")
                assert normalized == texts[name.replace("full-time-", "part-time-", 1)], (name, "Content differs beyond graduation")
        print(f"PASS: all {len(names)} CVs have the expected graduation dates and include new papers and software exactly once; bibliography entries and publication groups are preserved.")


if __name__ == "__main__":
    check(Path(__file__).resolve().parent)

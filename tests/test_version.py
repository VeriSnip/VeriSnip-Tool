from importlib.metadata import version

import pytest

from VeriSnip.vs_build import main


@pytest.mark.parametrize("flag", ["-V", "--version"])
def test_version_without_build(flag, monkeypatch, capsys, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["vs_build", flag])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == f"vs_build {version('VeriSnip')}"
    assert not list(tmp_path.iterdir())

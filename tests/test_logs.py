from secpy.log_analyzer import analyze_log

def test_failed_logins(tmp_path):
    log_file=tmp_path / "security.log"

    log_file.write_text(
        "2026-08-20 LOGIN_FAILED user=admin\n"
        "2026-08-20 LOGIN_FAILED user=admin\n",
        encoding="utf-8"
    )

    result= analyze_log(log_file)

    assert result["failed_logins"]==2
    assert result["failed_users"]["admin"] == 2
    
"""국내·해외주식 통합 종목별 실현손익 (POST /common/inquiry/v1/tradingPnl) — HTS 8229.

2026-11-19 신설. 기존 /krstock/inquiry/v1/tradingPnl(국내만)을 대체한다(기존은 2026-12-20 삭제됨).

🔴 응답 블록 순서가 기존 API 와 **반대**다 — Output_0 = 종목별 목록(배열) · Output_1 = 합계(객체).
   종목코드는 국내 6자리·해외 티커가 함께 온다(iem_cd). 국가는 fc_sec_trd_nat_cd_nm, 통화는 cur_cd.

입력값은 기간손익(snippets/common/period_pnl)과 같다 — dmt_ose_dit_cd 0.전체 1.국내 2.해외 ·
   fc_sec_trd_nat_cd 000.전체 200.미국 … · iqr_dit 1.거래통화 2.원화 · bnc_tp_cd 0.전체 1.온주 2.소수점.
   특정 종목만 보려면 iem_cd 를 넣는다(선택 입력).
⚠️ 수수료율을 가정해 계산하므로 실제 손익과 차이가 날 수 있다(명세 문구).
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from nhplug import call


def trading_pnl(act_no: str, iqr_sta_dt: str, iqr_end_dt: str, dmt_ose_dit_cd: str = "0",
                fc_sec_trd_nat_cd: str = "000", iqr_dit: str = "2", bnc_tp_cd: str = "0",
                iem_cd: str | None = None) -> dict:
    """종목별 실현손익. 날짜는 YYYYMMDD. iem_cd 를 주면 그 종목만."""
    body = {
        "act_no": act_no,
        "iqr_sta_dt": iqr_sta_dt,
        "iqr_end_dt": iqr_end_dt,
        "bnc_tp_cd": bnc_tp_cd,
        "dmt_ose_dit_cd": dmt_ose_dit_cd,
        "iqr_dit": iqr_dit,
        "fc_sec_trd_nat_cd": fc_sec_trd_nat_cd,
    }
    if iem_cd:
        body["iem_cd"] = iem_cd
    return call("/common/inquiry/v1/tradingPnl", body)


if __name__ == "__main__":
    acct = os.environ.get("NHPLUG_DEFAULT_ACCOUNT", "여기에_계좌번호")
    print(trading_pnl(acct, "20261101", "20261130"))

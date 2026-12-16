"""국내·해외주식 통합 기간손익 (POST /common/inquiry/v1/periodPnl) — HTS 8224.

2026-11-19 신설. 아래 기존 API 를 대체한다(기존은 종료 예정 — 고객 공지: 12/1 까지 병행).
   국내 /krstock/inquiry/v1/dailyPnl(실현손익추이) · 해외 /gbstock/inquiry/v1/periodPnl(기간손익)

🔴 응답 블록 순서가 기존 API 와 **반대**다 — Output_0 = 일자별 목록(배열) · Output_1 = 합계(객체).
   기존 코드의 경로만 바꾸면 합계와 목록이 뒤바뀐다.

입력값 (자산군 llms-full.txt 가 정본)
   dmt_ose_dit_cd     국내해외구분   0.전체 1.국내 2.해외
   fc_sec_trd_nat_cd  거래국가       000.전체(국내만 볼 때도 000) 200.미국 070.일본 120.홍콩 160.상해 170.심천
   iqr_dit            조회구분       1.거래통화기준 2.원화기준
   bnc_tp_cd          잔고유형       0.전체 1.온주 2.소수점
⚠️ 금액·수량은 숫자(실수)로 온다. 수수료율을 가정해 계산하므로 실제 손익과 차이가 날 수 있다(명세 문구).
연속조회: 더 있으면 응답 헤더 cts_flag=Y 다. 전체가 필요하면 nhplug.paginate() 를 쓴다.
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from nhplug import call

ALL, DOMESTIC, OVERSEAS = "0", "1", "2"   # dmt_ose_dit_cd


def period_pnl(act_no: str, iqr_sta_dt: str, iqr_end_dt: str, dmt_ose_dit_cd: str = ALL,
               fc_sec_trd_nat_cd: str = "000", iqr_dit: str = "2", bnc_tp_cd: str = "0") -> dict:
    """기간손익. 날짜는 YYYYMMDD. iqr_dit: 2=원화기준(기본) / 1=거래통화기준."""
    return call("/common/inquiry/v1/periodPnl", {
        "act_no": act_no,
        "iqr_sta_dt": iqr_sta_dt,
        "iqr_end_dt": iqr_end_dt,
        "bnc_tp_cd": bnc_tp_cd,
        "dmt_ose_dit_cd": dmt_ose_dit_cd,
        "iqr_dit": iqr_dit,
        "fc_sec_trd_nat_cd": fc_sec_trd_nat_cd,
    })


if __name__ == "__main__":
    acct = os.environ.get("NHPLUG_DEFAULT_ACCOUNT", "여기에_계좌번호")
    print(period_pnl(acct, "20261101", "20261130"))

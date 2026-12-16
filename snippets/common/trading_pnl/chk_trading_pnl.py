import os
from datetime import date, timedelta
from trading_pnl import trading_pnl

if __name__ == "__main__":
    acct = os.environ.get("NHPLUG_DEFAULT_ACCOUNT")
    assert acct, "환경변수 NHPLUG_DEFAULT_ACCOUNT 에 계좌번호를 설정하세요."
    end = date.today()
    data = trading_pnl(acct, (end - timedelta(days=30)).strftime("%Y%m%d"), end.strftime("%Y%m%d"))
    print("rsp_msg:", data.get("rsp_msg"))                 # 매매가 없으면 블록이 비어 올 수 있다 — 오류가 아니다
    rows, total = data.get("Output_0") or [], data.get("Output_1") or {}
    print("종목별:", len(rows), "건 · 실현손익합계:", total.get("fc_rzt_pls_sum"))
    print("OK")

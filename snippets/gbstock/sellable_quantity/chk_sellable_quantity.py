import os
from sellable_quantity import sellable_quantity

if __name__ == "__main__":
    acct = os.environ.get("NHPLUG_DEFAULT_ACCOUNT")
    assert acct, "환경변수 NHPLUG_DEFAULT_ACCOUNT 에 해외거래 계좌번호를 설정하세요."
    ticker = os.environ.get("NHPLUG_TEST_TICKER", "AAPL")

    data = sellable_quantity(acct, ticker)
    o0 = data.get("Output_0") or {}
    if isinstance(o0, list):
        o0 = o0[0] if o0 else {}
    print("티커:", ticker)
    if not o0:
        # 보유하지 않은 종목이면 HTTP 200 + 「해당 잔고가 없습니다」 로 온다 — 호출 자체는 정상이다.
        print("서버 메시지:", data.get("rsp_cd"), data.get("rsp_msg"),
              "→ 보유 종목으로 보려면 NHPLUG_TEST_TICKER 에 그 티커를 넣으세요.")
    else:
        print("매도가능수량:", o0.get("sll_pbl_qty"), "| 통합(온주+소수점):", o0.get("itg_sll_pbl_qty"))
        assert "sll_pbl_qty" in o0, "매도가능수량(sll_pbl_qty) 없음"
    print("OK")

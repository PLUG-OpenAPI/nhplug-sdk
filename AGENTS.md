# AGENTS.md — NH투자증권 Open API 개발 규칙 (AI 에이전트용)

이 저장소로 개발하는 AI 코딩 에이전트(Antigravity·Cursor·Claude Code 등)는 아래 규칙을 따른다.

## 설치 — `pip install nhplug` (패키지명 `nhplug`, 저장소명 `nhplug-sdk`)
- 배포되는 것: `nhplug`(코어) · `nhplug.realtime`(WebSocket) · `nhplug.instruments`(종목마스터 파서 + `.h` 28종).
- 배포되지 않는 것: `snippets/` `examples/` `pipeline/` `guides/` — 저장소를 clone 해서 참고한다.
- `pip install "nhplug[instruments]"` 로 pandas 를 함께 설치하면 마스터가 DataFrame 으로 온다.
- ⚠️ 저장소 경로 `instruments/` 는 설치 시에만 `nhplug/instruments/` 로 매핑된다(`package-dir`).
  **헤더 `.h` 의 GitHub 링크가 포털에 게시돼 있어 저장소 경로를 옮기면 안 된다.**

## 저장소 개요
- `nhplug/` : 공용 클라이언트(토큰 발급·캐시, Input_0 봉투, 헤더 자동) + `realtime.py`. 새 코드는 이걸 재사용한다.
- `snippets/` : 기능 단위 실행 샘플(기능당 폴더 = 호출.py + chk_검증.py). 특정 기능 구현 시 참고.
- `examples/` : 카테고리 통합 예제.
- `pipeline/` : 설계→검증→실행 파이프라인 골격.
- `docs/` : 도메인 명세의 로컬 사본 위치(`scripts/fetch_docs.py` 로 받음, 커밋 안 함). 정본은 도메인 URL(아래).

## 🗺️ 파일 지도 — 무엇을 알고 싶을 때 어디를 여는가

⚠️ **GitHub 은 폴더 목록(`/tree/`)을 크롤러에 막아 둔다.** 아래 링크로 직접 열어야 한다.
파일 목록이 필요하면 이 표와 [README 「구성」 절](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/README.md)을 본다.

| 알고 싶은 것 | 열어볼 파일 |
|---|---|
| REST 호출 · `rsp_cd`·`rsp_msg` 꺼내기(판정 없음) · **연속조회** · **유량 스로틀** | [nhplug/client.py](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/nhplug/client.py) |
| WebSocket 구독 · 포트 라우팅 · **서버 한도** · TLS | [nhplug/realtime.py](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/nhplug/realtime.py) |
| 토큰 발급·캐시 · **호스트 가드** · 브랜드 판정 | [nhplug/auth.py](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/nhplug/auth.py) |
| 오류 분류(`config`·`auth`·`rate_limit`·`network`·`http`) | [nhplug/errors.py](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/nhplug/errors.py) |
| `.env` 탐색 순서 | [nhplug/\_env.py](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/nhplug/_env.py) |
| **실시간 채널 27종** · `tr_key` 대응표 | [docs/realtime_channels.md](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/docs/realtime_channels.md) |
| **종목마스터 28종** 목록 · 파서 사용법 | [instruments/README.md](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/instruments/README.md) |
| `.mst` 파싱 구현 | [instruments/master.py](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/instruments/master.py) |
| **SDK 없이** 원시 호출(urllib·requests) | [snippets/standalone/README.md](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/snippets/standalone/README.md) |
| 계좌구분(`acct_type`) 판정 예제 | [snippets/common/list_accounts](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/snippets/common/list_accounts/list_accounts.py) |
| 실시간 구독 예제·검증 | [snippets/krstock/realtime_execution](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/snippets/krstock/realtime_execution/chk_realtime_execution.py) |
| AI IDE 규칙 파일(고객 배포용) | [templates/README.md](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/templates/README.md) |
| 설치부터 첫 실행까지 절차 | [guides/antigravity.md](https://github.com/PLUG-OpenAPI/nhplug-sdk/blob/main/guides/antigravity.md) |
| **대화로 조회**(MCP 서버) | [nhplug-mcp](https://github.com/PLUG-OpenAPI/nhplug-mcp) |

**명세 자체**를 알고 싶으면 저장소가 아니라 도메인을 본다 → 아래 「문서 (Source of Truth)」 절.

## 문서 (Source of Truth) — 도메인이 정본(SSOT)
- 전체 개요·인증·공통 규약: https://www.nhplug.com/llms.txt (나무) · https://www.n2plug.com/llms.txt (N2)
- 자산군 정본(llms-full.txt·overview.md·README.md): https://www.nhplug.com/openapi-docs/<domain>/ (나무) · https://www.n2plug.com/openapi-docs/<domain>/ (N2)
  (domain: common · krstock · gbstock · krfuture · gbfuture · krbond · krgold)
- 엔드포인트·필드·필수여부·형식은 위 **도메인 자산군 llms-full.txt** 를 정본으로 따른다(2026-12 개정으로 자산군 openapi.json 은 없어졌다). 로컬 사본이 필요하면 `python scripts/fetch_docs.py` 로 `docs/` 에 받는다(커밋 안 함).
- 🔴 **에러 처리(가장 중요)**: **SDK 는 업무 성공/실패를 판정하지 않는다.** 기준은 HTTP 상태코드 하나다.

  | HTTP | `call()` 동작 |
  |---|---|
  | **200** | 응답 본문을 **그대로** 반환. 예외 없음. `rsp_cd`·`rsp_msg` 도 손대지 않음 |
  | **200 아님** | `NhplugError`(category: `config`\|`auth`\|`rate_limit`\|`network`\|`http`) — 본문은 `.raw` 에 원문 그대로 |

  ```python
  from nhplug import call, status_of

  data = call("/krstock/quote/v1/currentPrice", {"iem_cd": "005930", "market_cd": "UNT"})
  rsp_cd, rsp_msg = status_of(data)      # 꺼내 줄 뿐 — 판정하지 않는다
  print(rsp_msg)                         # 서버가 보낸 문장 그대로

  price = (data.get("Output_0") or {}).get("stck_prpr")
  if price is None:                      # 기대한 값이 왔는지는 호출자가 직접 확인
      print("⚠️ 현재가 없음. 위 rsp_msg 확인")
  ```

  **왜 판정하지 않나**: **같은 `rsp_cd` 값이 API 에 따라 정상일 수도 오류일 수도 있다.** 어떤 코드 목록도
  전수가 될 수 없고, 판정하면 정상 응답을 실패로(또는 그 반대로) 오판해 사용자에게 잘못 알린다.

  ⚠️ **`if rsp_cd == "00000"` 같은 코드를 절대 쓰지 말 것.** 코드값을 비교하는 판정은 API 를 바꾸면 무너진다.
  **`rsp_msg` 문장을 읽고 판단한다.** 규약 정본은 [llms.txt](https://www.nhplug.com/llms.txt) (N2: https://www.n2plug.com/llms.txt) 의 「성공 판정」 절.

  🔴 **주문 등 되돌릴 수 없는 처리 전에는 직전 응답의 `rsp_msg` 를 반드시 확인한다.** SDK 가 막아 주지 않는다.

  ⚠️ 0.4.0 에서 `is_success()`·`success_codes()`·`NHPLUG_SUCCESS_CODES`·`category="business"` 가 **삭제됐다.**
  코드값 목록(`00000`·`00166`·`00221`·`13578`)도 코드베이스에서 사라졌다 — **되살리지 말 것.**
- **토큰(중요)**: 24시간 유효. `~/.nhplug/` 에 **파일 캐시**되어 프로세스가 바뀌어도 재사용된다(재발급 1회 = 보안 알림 1건).
  캐시 파일 권한은 OS 기본값이다(별도 chmod 없음). 공유 환경이면 `NHPLUG_TOKEN_CACHE_DIR` 로 옮기거나 `NHPLUG_TOKEN_CACHE=0`.
  **재발급은 401(토큰 무효)일 때만.** `429`(유량 초과) 재시도에는 기존 토큰을 그대로 쓴다 — 토큰을 직접 재발급하는 코드를 새로 만들지 말 것.
- **429(IGW42902)**: 자동 재시도하지 않는다. `NhplugError(category="rate_limit")` 로 올라오며 `retry_after_ms` 를 참고해 **호출 간격을 늘려서**(실측 초당 5회 수준) 재시도할지 호출자가 결정한다.

## ⚠️ MCP 와 SDK 는 호출 식별자가 다르다 (섞지 말 것)
- **SDK 는 URI 경로**로 호출한다: `call("/krstock/quote/v1/currentPrice", {"iem_cd": "005930", "market_cd": "KRX"})`
- **MCP 는 operationId**로 호출한다: `call_api("krstockQuoteCurrentPrice", {...})`
- `call("krstockQuoteCurrentPrice", ...)` 처럼 **operationId 를 SDK 에 넣으면 실패한다.**
  MCP 로 조회하던 흐름을 그대로 코드로 옮길 때 자주 발생하는 실수다.
- 이 차이는 의도된 것이다. **경로는 프로토콜 식별자**(실제 HTTP 주소)이고,
  **operationId 는 명세 문서의 이름표**라 명세 재생성 시 바뀌거나 사라질 수 있다.
- 자산군 `README.md` 표에 `URI` 와 `operationId` 가 나란히 있다 — **SDK 코드에는 `URI` 칸을 쓴다.**

## 인증·통신 규약
- 토큰 발급: POST /oauth2/token, 쿼리파라미터 appkey, appsecretkey, grant_type=client_credentials, scope=oob,
  Content-Type: application/x-www-form-urlencoded → 응답 access_token
- 발급 토큰은 만료 전까지 캐시·재사용한다(매 호출 재발급 금지). → `nhplug/auth.py` 가 이미 처리.
- 이후 REST 호출 헤더: **Authorization: Bearer {token} 하나뿐.** x-client-id·x-client-secret 는 보내지 않는다(명세상 불필요).
- 요청 바디 {"Input_0": {...}}, 응답 Output_0(+Output_1) + rsp_cd/rsp_msg 봉투.
  **성공 판정은 위 「에러 처리」 절을 따른다** — SDK 는 판정하지 않으니 `rsp_msg` 를 직접 읽는다.
  `rsp_cd` 코드값을 비교하는 코드를 만들지 말 것.
- 계좌 목록: POST /n2/acctinfo (입력 없음) → Output_0[].acct_no · acct_type. acct_no 값을 잔고·주문의 act_no 로 사용(필드명 다름, 값 동일).

## 🔴 정규장 / 전체장 — 빠뜨리기 쉬운 **필수** 파라미터 (명세 260911 · KRX 시간연장)

KRX 거래시간이 연장돼 **정규장외 시세가 섞이게 되면서**, 어느 시간대 기준으로 볼지를
호출자가 지정해야 한다. 아래 6개 API 는 이 값이 **필수**다 — 빠뜨리면 호출이 **실패**한다.

| 파라미터 | 값 | 필수인 API |
|---|---|---|
| **`view_main_yn`** | `Y` 정규장 · `N` 전체장(정규장+정규장외) | 시세 — `currentDaily`·`currentExecution`·`period` |
| **`aly_qut_cd`** | `1` 정규장 · `2` 전체장 | 조회 — `balance`·`assetStatus`·`realizedPnl` |

- ⚠️ **`qut_dit_cd` 와 다른 축이다.** `qut_dit_cd`(UNT/KRX/NXT)는 어느 **시장**, `aly_qut_cd`는 어느 **시간대**.
  둘 다 넣어야 한다.
- `currentPrice`(현재가)는 **입력이 바뀌지 않았다.** 대신 응답에 정규장 기준값이 추가됐다:
  `main_cls_prpr`·`main_cls_vrss_sign`·`main_cls_vrss`·`main_cls_ctrt` + `market_status`
  + NXT VI 예상 `nxt_vi_antc_sdpr`·`nxt_vi_antc_mxpr`·`nxt_vi_antc_llam`
- 실시간 체결가(`oc`·`nc`·`mc`)에도 같은 목적의 필드가 붙었다 —
  `marketgb`(시장구분) · `main_close`·`market_sign`·`market_change`·`market_chrate`(정규장 기준).
  예상체결(`oa`·`na`·`ma`)에는 `vi_exch_code`(VI 발동 거래소).
- 기존 동작을 유지하려면 **정규장(`Y`/`1`)** 을 쓴다. 전체장으로 바꾸면 시간외가 섞여 결과가 달라진다.

## 주문 코드값 변경 (명세 260911)
- `orr_cnd_dit_cd` 주문조건에 **`05.GTP` 추가** (기존 `00.없음` `01.IOC` `02.FOK`).
- 🔴 **매수(`cashBuy`)에서 `81.시간외단일가` 가 없어졌다.** 매도(`cashSell`)·신용에는 그대로 있다.
  매수에 `81` 을 쓰던 코드는 깨진다.

## 계좌구분(acct_type) — 환경과 맞는 계좌를 골라야 한다 (중요)
- `/n2/acctinfo` 는 **여러 구분의 계좌를 섞어서** 내려준다. 계좌구분이 호출 환경을 결정한다.

  | `acct_type` | 용도 | 사용 도메인 |
  |---|---|---|
  | `01` | 🔴 운영 (일반) | `api.…:8443` |
  | `02` | 🔴 운영 (주문대리인) | `api.…:8443` |
  | `03` | 🟢 모의투자 | `moapi.…:8443` |

- **운영 도메인에 `03` 계좌를, 모의투자 도메인에 `01`·`02` 계좌를 쓰면 실패한다.** 첫 계좌를 무조건 집어 쓰는 코드를 쓰지 말 것.
- 헬퍼: `snippets/common/list_accounts` 의 `usable_accounts()` 가 현재 `NHPLUG_BASE_URL` 환경에 맞는 계좌만 걸러 준다(`current_env()` 로 live/mock 판별).
- 실시간(WebSocket): 접속 wss://<host>:7070(국내 시세 + **통보 전부**)·7080(**해외 시세 8종** — 해외주식 RH·rh·RC·rc / 해외파생 FH·fh·FC·fc)·moapi 17070(**통보 d0·d1·d2·d3·dj·dk 만** — 시세·de·dv·dn 은 WSS10006, subscribe() 가 ValueError 로 막는다). ⚠️ 채널코드는 **대소문자 구분** — 해외주식 지연 `rh`·`rc`(7080) vs 국내파생 지수옵션미니 `rH`·`rC`·`rE`(7070). tr_cd 를 소문자로 정규화하지 말 것. 구독 {"header":{"token":TOKEN,"tr_type":"1"},"body":{"tr_cd":<채널코드>,"tr_key":<종목코드>}}, 해제 tr_type=2. 푸시 {"header":{tr_cd,tr_key},"body":{...}}. 토큰은 header.token 으로만 전달(운영 발급). 채널코드·필드는 자산군 llms-full.txt 의 「실시간 채널」 절 참조. 예: snippets/krstock/realtime_execution.

## 주문가능수량 — 국내·해외 구조가 다르다 (중요)
- **국내**: 매수 `/krstock/inquiry/v1/buyableQuantity` · 매도 `/krstock/inquiry/v1/sellableQuantity` — **API 2개로 분리**.
  매도는 명세상 iem_cd 가 선택이지만 **실제로는 필수**(없으면 rsp_cd 10006 "종목코드 항목을 입력하세요").
- **해외**: `/gbstock/inquiry/v1/buyableAmount` **API 1개**에서 `pcs_dit` 로 구분한다.
  1.매수가능금액 2.매수가능수량 **3.매도가능수량**. (4·5 예약 조회는 261218 명세에서 빠졌다)
  (엔드포인트 이름이 "buyable" 이라 매도가 없어 보이지만, pcs_dit=3 으로 조회한다)
- 응답의 매도가능수량 필드는 국내·해외 모두 `sll_pbl_qty`.
- 해외 수량은 **실수**로 온다(소수점 매매). `itg_orr_pbl_qty`·`itg_sll_pbl_qty` = 온주+소수점 통합.
  보유수량 `hld_qty` 는 261218 에서 빠졌다 → 잔고 API 로 본다. 입력 `oss_orr_knd_cd` 도 빠졌다(보내도 무시되지만 넣지 말 것).
- 샘플: `snippets/krstock/sellable_quantity`, `snippets/gbstock/sellable_quantity`.

## 종목마스터(.mst) — instruments/
- 🔴 **구조체 정본은 포털**이다 — `https://www.nhplug.com/instruments/<파일명>.h` (N2: `www.n2plug.com`).
  `.mst` 와 1:1 대응이며 인증 없이 받을 수 있다. 필드 오프셋·길이가 필요하면 이 파일을 읽는다.
- 파서(`instruments/master.py`)는 **`.h` 를 포털에서 받아서** 쓴다(`.mst` 와 같은 서버 · 캐시 6h).
  구조체가 개정돼도 **자동 반영**되며 PyPI 재배포가 필요 없다.
  저장소의 `instruments/headers/*.h` (28종)는 **오프라인 폴백**이며 정본이 아니다
  (원격을 끄려면 `NHPLUG_HEADERS_REMOTE=0`). **필드를 추측하지 말고 헤더를 읽을 것.**
- 사용: `from master import load_master; df = load_master("m_new_stock")` (자동 다운로드·캐시). 포털에서 받은 파일은 `path=` 로 지정.
- **다운로드는 인증 불필요**(토큰·`x-client-*` 헤더 없이 공개 접근). 마스터 받으려고 토큰을 발급하지 말 것.
- **브랜드**: `.h` 의 `@url` 은 나무(`www.nhplug.com/instruments`) 기준이다. **N2 는 `NHPLUG_INSTRUMENTS_BASE=https://www.n2plug.com/instruments`** 로 전환한다(캐시는 도메인별로 분리됨).
- 공통 규칙: CP949 · 고정길이 · 파일헤더 없음 · 레코드 끝 1B LF · **반드시 "rb" 로 열 것** · NUL 종료 아님(길이 슬라이싱 후 rstrip) · **파일크기 % 레코드크기 == 0** 검증 필수.
- 함정(파서가 이미 처리): 지수옵션 `sPrice`는 ×100이라 **/100** 필요(주식옵션 `sValue`는 스케일 없음) · 위클리 `sMonth`는 **YYMMWW(주차)** · 콜풋은 **CP949 한글 2바이트** · 지수편입은 **`=="Y"`로만** 판정(공백≠N) · 한글종목명 선두 `*`·`#`는 지수 마커.
- `.mst` 원본은 **커밋 금지**(gitignore). 매일 갱신되며 포털이 배포 정본.

## 주문 필드 형식 (중요)
- 종목코드 iem_cd: 6자리 그대로 (예: 005930, 앞에 'A' 붙이지 않는다)
- 주문가격 orr_pr: 원 단위 정수 그대로 (예: 70000). 지정가 nmn_pr_tp_cd='01' + orr_pr, 시장가='05'(orr_pr 생략)
- 시세 조회(현재가 등) 종목코드도 iem_cd(6자리) + market_cd(KRX/NXT/UNT) 를 쓴다. (구 shrn_iscd 폐지)
- 형식이 의심되면 해당 자산군 llms-full.txt 의 API 절을 확인한다: https://www.nhplug.com/openapi-docs/<domain>/llms-full.txt (또는 `python scripts/fetch_docs.py` 후 docs/<domain>/llms-full.txt).

## 🔴 손익 조회는 통합 API 로 (2026-11-19 신설 · 기존 5종 2026-12-20 삭제됨)
- 국내·해외주식 손익은 **`/common/inquiry/v1/` 통합 API** 를 쓴다. 아래 기존 API 는 **삭제됐다**(HTTP 404 `IGW40401`).

  | 삭제됨 (2026-12-20) | 대신 |
  |---|---|
  | `/krstock/inquiry/v1/dailyPnl` 실현손익추이 | `/common/inquiry/v1/periodPnl` |
  | `/krstock/inquiry/v1/tradingPnl` 종목별실현손익 | `/common/inquiry/v1/tradingPnl` |
  | `/krstock/inquiry/v1/dailyTradingPnl` 종목별일별매매내역 | `/common/inquiry/v1/dailyTradingPnl` |
  | `/gbstock/inquiry/v1/periodPnl` 기간손익 | `/common/inquiry/v1/periodPnl` |
  | `/gbstock/inquiry/v1/periodPnlDetail` 기간손익상세 | `/common/inquiry/v1/periodPnlDetail` |

- 🔴 **응답 블록 순서가 기존과 반대다** — 통합 API 는 `Output_0`=목록(배열) · `Output_1`=합계(객체). 경로만 바꿔 옮기면 합계·목록이 뒤바뀐다.
- 국내만: `dmt_ose_dit_cd=1`·`fc_sec_trd_nat_cd=000` / 해외만: `dmt_ose_dit_cd=2` (국가 200.미국 070.일본 120.홍콩 160.상해 170.심천). `iqr_dit` 1.거래통화 2.원화.
- 금액·수량은 **숫자(실수)** 로 온다. 수수료율을 가정한 계산이라 실제 손익과 차이가 날 수 있다(명세 문구).
- `/krstock/inquiry/v1/realizedPnl`(잔고 실현손익)은 삭제 대상이 **아니다** — 그대로 쓴다.
- 예제: `snippets/common/period_pnl` · `snippets/common/trading_pnl`. 필드 정본: https://www.nhplug.com/openapi-docs/common/llms-full.txt

## 🔴 시각(HHMMSS)은 24 이상이 올 수 있다 (llms.txt 공통 규약)
- 해외주식 시세는 미국 동부 현지시각이며 자정 이후 주간거래는 **전 거래일 날짜에 `240000`~`275959`** 로 온다.
  국내 야간선물 장종료는 **`300000`**(익일 06:00). `datetime.strptime(t, "%H%M%S")` 로 바로 바꾸면 **예외가 난다** — 24 이상을 허용해 파싱할 것.

## 🔴 기간별 시세 함정 (명세 261015 · 실측 2026-11-10)
- **주기 코드 `gubun` 이 국내·해외 반대다.** 국내 `/krstock/quote/v1/period` 1.일 2.주 3.월 4.년 5.분 6.초 7.틱 /
  해외 `/gbstock/quote/v1/period` 1.틱 2.분 3.일 4.주 5.월. 국내 값을 해외에 옮기면 **오류 없이** 틱이 온다.
  샘플 `snippets/{krstock,gbstock}/period/period.py` 의 상수(`DAY`·`WEEK`·`MONTH`)를 쓴다.
- **국내 `market_cd=UNT` + `view_main_yn=Y`(정규장) 는 2026-09-14 이후 데이터만 온다** — `period`·`currentDaily` 모두.
  연속조회로도 늘지 않는다. 긴 기간(백테스트 등)은 `market_cd=KRX` 로 조회한다.
- 해외 `period` 는 필수 입력 8개(`iem_cd`·`end_dt`·`count`·`maxavg`·`gubun`·`xtick`·`today_cls`·`market_cls`). 일·주·월봉은 `xtick="0001"`.
- 캔들은 국내·해외 모두 `Output_1`(최신이 앞). 국내는 값이 문자열, 해외는 숫자로 온다.

## 환경 (Base URL) — 호출 대상은 .env 의 NHPLUG_BASE_URL, 기본값 api(운영)
- 🔴 운영 (Live) [기본]:             https://api.nhplug.com:8443
- 🟢 모의투자 (Mock) 교육·시뮬레이션: https://moapi.nhplug.com:8443
- 접근토큰(/oauth2/token)은 운영(api) 전용 — 모의투자 미제공. 호출이 moapi 여도 토큰은 api 에서 발급(NHPLUG_AUTH_URL, 기본 api).
- **브랜드(도메인)**: 위는 나무(nhplug.com) 기준. **N2 고객은 NHPLUG_BASE_URL·NHPLUG_AUTH_URL 을 둘 다 n2plug.com 으로** 설정한다(운영 api.n2plug.com / 모의 moapi.n2plug.com). API·필드는 동일, 도메인만 다름. AUTH_URL 까지 같은 브랜드로 안 바꾸면 토큰 발급이 실패한다.

## 설정 파일 — 한 곳만 고친다 (중요)
- 자격증명·도메인은 **`.env` 한 파일**에서 읽는다. 코드에 URL·키를 직접 쓰거나 스크립트마다 따로 지정하지 말 것.
- 우선순위: **실제 환경변수 > `NHPLUG_ENV_FILE` > 프로젝트 `.env`(CWD 기준 상위 탐색) > 전역 `~/.nhplug/.env`**.
  빈 값은 다음 순위에서 보충되므로, 전역에 공통 설정을 두고 프로젝트에서 필요한 줄만 덮어쓸 수 있다.
- 어떤 파일을 읽었는지는 `from nhplug import loaded_files; loaded_files()` 로 확인한다(설정 문제 진단 1순위).
- ⚠️ **브랜드 전환은 3줄 모두**: `NHPLUG_BASE_URL`(호출) · `NHPLUG_AUTH_URL`(토큰) · `NHPLUG_INSTRUMENTS_BASE`(종목마스터).
  하나라도 빠지면 그 기능만 조용히 나무 도메인으로 간다. 실시간(WS) 주소는 BASE_URL 에서 자동 유도된다.

## 보안·안전 규칙 (필수)
- 앱키/앱시크릿은 코드에 하드코딩하지 않는다. .env(NHPLUG_APP_KEY/NHPLUG_APP_SECRET)에서 읽는다. .env 는 커밋 금지.
- 기본 호출 대상은 운영(api). 개발·교육·시뮬레이션은 모의투자(moapi)로 전환한다.
- 주문(매수/매도) 실행 전 로그를 남기고, **업무 오류면 중단한다**(판정은 위 「에러 처리」 절 — `rsp_msg` 우선).
  🔴 **업무 오류는 예외가 아니다.** HTTP 200 으로 오므로 `try/except NhplugError` 만으로는 잡히지 않는다.
  주문 직전 단계(잔고·가능수량 조회 등)의 응답마다 **기대한 값이 있는지 + `rsp_msg`** 를 확인하고, 아니면 주문하지 말고 중단하는 코드를 쓴다.
  `NhplugError` 는 HTTP 200 이 아닐 때(인증·유량·네트워크 등)만 올라온다.
- 실주문은 사람 확인 절차를 둔다. 완전 무인 실거래는 지양.

## 개발 환경 (프로젝트 격리)
- 전용 가상환경(.venv)을 사용한다. 패키지를 전역(global)에 설치하지 말고 .venv 활성화 후 설치한다.
- 새 의존성은 requirements.txt(또는 pyproject.toml)에 반영한다. .venv/ 는 커밋하지 않는다.

## 코드 스타일
- 언어: Python(requests). 모든 API 호출에 타임아웃·예외처리·에러코드 로깅을 포함한다.
- 인증·HTTP 로직은 nhplug 패키지를 재사용하고 중복 구현하지 않는다.

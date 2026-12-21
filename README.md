# nhplug-sdk

[![PyPI](https://img.shields.io/pypi/v/nhplug?color=0073b7&label=pip%20install%20nhplug)](https://pypi.org/project/nhplug/)
[![Python](https://img.shields.io/pypi/pyversions/nhplug)](https://pypi.org/project/nhplug/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Docs](https://img.shields.io/badge/docs-www.nhplug.com-informational)](https://www.nhplug.com/llms.txt)

> 🏛️ **NH투자증권 공식 Open API(NHPLUG) 지원 저장소입니다.** &nbsp;·&nbsp; 포털 [www.nhplug.com](https://www.nhplug.com) &nbsp;·&nbsp; 계정 [@PLUG-OpenAPI](https://github.com/PLUG-OpenAPI) &nbsp;·&nbsp; 문의 apisupport@nhsec.com

NH투자증권 **NHPLUG** REST Open API 를 파이썬으로 쉽게 쓰기 위한 **라이브러리 · 샘플코드 · 종목마스터 파서** 모음입니다. Python 개발자와 AI 코딩 도구(Antigravity·Cursor·Claude) 모두를 위한 개발자 키트입니다.

**어떻게 쓰시겠어요?**

| 하고 싶은 일 | 방법 | 시작 |
|---|---|---|
| 내 프로그램에 넣기 (자동매매) | **PyPI** | `pip install nhplug` |
| 예제 보며 배우기 | **이 저장소** | `git clone` 후 `snippets/` |
| 대화로 시세·잔고 조회 (코딩 불필요) | [nhplug-mcp](https://github.com/PLUG-OpenAPI/nhplug-mcp) | Claude·ChatGPT 데스크톱 앱에 등록 ([방법](https://github.com/PLUG-OpenAPI/nhplug-mcp#3-ai-앱에-연결)) |

### AI·에이전트로 개발한다면

1. **명세 정본** — [llms.txt](https://www.nhplug.com/llms.txt) (N2: [n2plug.com/llms.txt](https://www.n2plug.com/llms.txt)) · 전체 문맥은 [llms-full.txt](https://www.nhplug.com/llms-full.txt)
2. **개발 규칙** — [AGENTS.md](AGENTS.md) (AI IDE 가 자동 로드) · [Antigravity·Cursor 가이드](guides/antigravity.md)
3. ⚠️ **호출 식별자 주의** — 이 SDK 는 **URI 경로**(`/krstock/quote/v1/currentPrice`), MCP 는 **operationId**(`krstockQuoteCurrentPrice`)를 씁니다. **섞어 쓰면 동작하지 않습니다.**

> 📢 **손익 조회는 통합 손익 API 4종으로** — 기존 국내·해외주식 손익 API 5종은 **2026-12-20 삭제됐습니다**(호출 시 HTTP 404).
>
> | 통합 API (공통 · 2026-11-19 신설) | 삭제된 기존 API (**2026-12-20**) |
> |---|---|
> | `/common/inquiry/v1/periodPnl` 기간손익 | 국내 `/krstock/inquiry/v1/dailyPnl` · 해외 `/gbstock/inquiry/v1/periodPnl` |
> | `/common/inquiry/v1/periodPnlDetail` 기간손익 상세 | 해외 `/gbstock/inquiry/v1/periodPnlDetail` |
> | `/common/inquiry/v1/tradingPnl` 종목별 실현손익 | 국내 `/krstock/inquiry/v1/tradingPnl` |
> | `/common/inquiry/v1/dailyTradingPnl` 종목별 일별 매매내역 | 국내 `/krstock/inquiry/v1/dailyTradingPnl` |
>
> 기존 경로를 쓰던 코드는 `IGW40401`(제공하지 않는 API URI)로 실패합니다. 위 표대로 경로를 바꾸세요.
> ⚠️ 통합 API 는 **응답 블록 순서가 반대**입니다(`Output_0`=목록 · `Output_1`=합계). 경로만 바꾸면 합계와 목록이 뒤바뀝니다.
> 예제: [`period_pnl`](snippets/common/period_pnl/period_pnl.py) · [`trading_pnl`](snippets/common/trading_pnl/trading_pnl.py) · 규칙: [AGENTS.md](AGENTS.md)

## 구성

**알고 싶은 것부터 찾아가세요.** 아래는 전부 클릭되는 링크입니다.

### 라이브러리 — `nhplug/`

| 파일 | 무엇이 들어 있나 |
|---|---|
| [`client.py`](nhplug/client.py) | REST 호출 · `Input_0` 봉투 · **연속조회(`cts`)** · **유량 스로틀** (업무 판정 없음) |
| [`realtime.py`](nhplug/realtime.py) | WebSocket 구독 · 접속 URL 유도 · **서버 한도 준수** · TLS |
| [`auth.py`](nhplug/auth.py) | 토큰 발급·캐시(24h) · **호스트 가드** · 브랜드 판정 |
| [`errors.py`](nhplug/errors.py) | `NhplugError` — `config`·`auth`·`rate_limit`·`network`·`http` |
| [`_env.py`](nhplug/_env.py) | `.env` 탐색 순서(환경변수 → 프로젝트 → 전역) |

### 샘플코드 — `snippets/` (기능당 폴더 = 호출 파일 + `chk_` 검증 파일)

| 분류 | 예제 |
|---|---|
| 인증 | [`issue_token`](snippets/auth/issue_token/issue_token.py) · [`token_cache`](snippets/auth/token_cache/README.md) |
| 공통 | [`list_accounts`](snippets/common/list_accounts/list_accounts.py) — 계좌구분(`acct_type`) 판정 포함 · [`period_pnl`](snippets/common/period_pnl/period_pnl.py) 기간손익 · [`trading_pnl`](snippets/common/trading_pnl/trading_pnl.py) 종목별 실현손익 (국내·해외 통합) |
| 국내주식 시세 | [`current_price`](snippets/krstock/current_price/current_price.py) · [`current_daily`](snippets/krstock/current_daily/current_daily.py) · [`period`](snippets/krstock/period/period.py) (일·주·월·년봉) · [`current_execution`](snippets/krstock/current_execution/current_execution.py) · [`current_investor`](snippets/krstock/current_investor/current_investor.py) · [`etf_current`](snippets/krstock/etf_current/etf_current.py) · [`realtime_execution`](snippets/krstock/realtime_execution/realtime_execution.py) |
| 국내주식 계좌·주문 | [`balance`](snippets/krstock/balance/balance.py) · [`buyable_quantity`](snippets/krstock/buyable_quantity/buyable_quantity.py) · [`sellable_quantity`](snippets/krstock/sellable_quantity/sellable_quantity.py) · [`order_cash_buy`](snippets/krstock/order_cash_buy/order_cash_buy.py) · [`order_cash_sell`](snippets/krstock/order_cash_sell/order_cash_sell.py) |
| 해외주식 시세 | [`current_price`](snippets/gbstock/current_price/current_price.py) · [`period`](snippets/gbstock/period/period.py) (일·주·월봉) |
| 해외주식 계좌·주문 | [`balance`](snippets/gbstock/balance/balance.py) · [`buyable_amount`](snippets/gbstock/buyable_amount/buyable_amount.py) · [`sellable_quantity`](snippets/gbstock/sellable_quantity/sellable_quantity.py) · [`order_buy`](snippets/gbstock/order_buy/order_buy.py) |
| **SDK 없이** | [`standalone/`](snippets/standalone/README.md) — urllib · requests 원시 예제 2종 |

> ⚠️ 해외는 매수/매도 가능수량이 `buyableAmount` **한 API**(`pcs_dit`)로 통합돼 있습니다 — [AGENTS.md](AGENTS.md) 참고.
>
> ⚠️ 기간별 시세의 주기 코드(`gubun`)는 **국내와 해외가 다릅니다** — 국내 `1`=일, 해외 `1`=틱. 각 `period.py` 의 상수(`DAY`·`WEEK`…)를 쓰세요.

### 문서 · 도구

| 경로 | 내용 |
|---|---|
| [`AGENTS.md`](AGENTS.md) | **AI 에이전트 규칙** — AI IDE 가 자동 로드. 파일 지도 포함 |
| [`docs/realtime_channels.md`](docs/realtime_channels.md) | 실시간 **27채널** 표 · `tr_key` 대응 · 서버 한도 |
| [`instruments/README.md`](instruments/README.md) | 종목마스터 **28종** 자산군별 목록 · 파서 사용법 |
| [`instruments/master.py`](instruments/master.py) | `.mst` 파서 (구조체 `.h` 를 포털에서 자동 로딩) |
| [`templates/README.md`](templates/README.md) | AI IDE 규칙 파일 3종 — 프로젝트에 복사해 사용 |
| [`guides/antigravity.md`](guides/antigravity.md) | Antigravity·Cursor 개발 가이드 |
| [`scripts/fetch_docs.py`](scripts/fetch_docs.py) | 도메인에서 최신 명세를 `docs/` 로 내려받기 |
| [`scripts/check_consistency.py`](scripts/check_consistency.py) | 문서·코드 일관성 검사(관리자용) |
| [`examples/krstock`](examples/krstock/krstock_examples.py) · [`pipeline/`](pipeline/README.md) | 카테고리 통합 예제 · 설계→검증→실행 골격 |

> **패키지(`pip install nhplug`)에 포함되는 것**: `nhplug/`(코어·실시간) + `instruments/`(파서·헤더 28종)
> **포함되지 않는 것**: `snippets/` `examples/` `pipeline/` `guides/` — 저장소를 clone 해서 참고하세요.

## 설치

```bash
pip install nhplug                 # 공용 클라이언트 + 실시간(WebSocket) + 종목마스터 파서
pip install "nhplug[instruments]"  # 종목마스터를 pandas DataFrame 으로 받고 싶을 때
pip install "nhplug[tls]"          # WebSocket 인증서 검증 실패(CERTIFICATE_VERIFY_FAILED) 시
```

```python
from nhplug import call
from nhplug.realtime import subscribe
from nhplug.instruments import load_master

call("/krstock/quote/v1/currentPrice", {"iem_cd": "005930", "market_cd": "KRX"})
load_master("m_new_stock")                      # 전 종목 마스터 (자동 다운로드·캐시)
subscribe(["005930"], print, max_messages=5)    # 실시간 체결가
```

> 패키지 이름은 `nhplug`, 저장소 이름은 `nhplug-sdk` 입니다. 샘플코드(`snippets/`·`examples/`)는 패키지에 포함되지 않으니 아래처럼 저장소를 받아 참고하세요.

## 저장소로 시작 (샘플코드 실행)

```bash
git clone https://github.com/PLUG-OpenAPI/nhplug-sdk
cd nhplug-sdk

# 의존성 설치 (uv 권장)
uv sync           # 또는: pip install requests python-dotenv

# 자격증명 설정
cp .env.example .env   # .env 에 NHPLUG_APP_KEY / NHPLUG_APP_SECRET 입력

# (선택) 도메인에서 최신 API 명세를 docs/ 로 내려받기 (AI 컨텍스트·오프라인용)
python scripts/fetch_docs.py
```

### 동작 확인 (함수 단위 샘플)

```bash
# 토큰 발급 → 현재가 → 계좌목록 순으로 확인
python snippets/auth/issue_token/chk_issue_token.py
python snippets/krstock/current_price/chk_current_price.py
python snippets/common/list_accounts/chk_list_accounts.py
```

### 통합 예제

```bash
cd examples/krstock
python krstock_examples.py
```

### SDK 없이 쓰기 — [`snippets/standalone/`](snippets/standalone/README.md)

API 호출 흐름을 이해하기 위한 **단독 실행 예제**입니다. 토큰 발급부터 실시간 시세까지 한 파일에 들어 있습니다.

| 파일 | REST | WebSocket |
|---|---|---|
| `nhplug_stock_demo1.py` | `urllib` (표준 라이브러리) | `websocket-client` |
| `nhplug_stock_demo2.py` | `requests` | `websockets` (async) |

```bash
cd snippets/standalone
cp .env.example .env       # ⚠️ 여기 .env 는 INI 형식 — 루트와 다릅니다
python nhplug_stock_demo1.py
```

## 설정 — 파일 하나만 관리하면 됩니다

자격증명과 도메인은 **`.env` 한 곳**에서 읽습니다. 코드마다 따로 지정할 필요가 없습니다.

| 순위 | 위치 | 용도 |
|---|---|---|
| 1 | **실제 환경변수** | CI·컨테이너·`claude_desktop_config.json` 등이 항상 이깁니다 |
| 2 | `NHPLUG_ENV_FILE=경로` | 팀 공용 설정 파일을 직접 지정 |
| 3 | **프로젝트 `.env`** | 현재 폴더에서 위로 올라가며 탐색 — 프로젝트별로 다르게 쓸 때 |
| 4 | **`~/.nhplug/.env`** | **한 번 만들면 모든 프로젝트에 공통 적용** (권장) |

빈 값은 다음 순위에서 보충되므로, 전역에 공통 설정을 두고 프로젝트에서 필요한 줄만 덮어쓸 수 있습니다.

```bash
# 전역 설정 (한 번만)
mkdir -p ~/.nhplug && cp .env.example ~/.nhplug/.env   # Windows: %USERPROFILE%\.nhplug\.env
```

```python
from nhplug import loaded_files, get_base_url, get_auth_url
loaded_files()     # 어떤 설정 파일을 읽었는지 확인 (문제 생기면 여기부터)
```

## 브랜드(도메인) — 나무(Namuh) / N2

API·필드·엔드포인트는 **완전히 동일**하고 **접속 도메인만 다릅니다.** 아래 예시는 나무(`nhplug.com`) 기준입니다.

| 브랜드 | 운영(Live) | 모의투자(Mock) | 문서·포털 |
|---|---|---|---|
| 나무(Namuh) | `api.nhplug.com:8443` | `moapi.nhplug.com:8443` | `www.nhplug.com` |
| N2 | `api.n2plug.com:8443` | `moapi.n2plug.com:8443` | `www.n2plug.com` |

> ⚠️ **N2 고객은 `.env` 에서 세 줄을 모두 n2plug 로** 바꾸세요. 하나라도 빠지면 그 기능만 조용히 나무 도메인으로 갑니다.
>
> ```env
> NHPLUG_BASE_URL=https://api.n2plug.com:8443          # 호출 (모의투자는 moapi.n2plug.com:8443)
> NHPLUG_AUTH_URL=https://api.n2plug.com:8443          # 토큰 — 안 바꾸면 인증 실패
> NHPLUG_INSTRUMENTS_BASE=https://www.n2plug.com/instruments   # 종목마스터
> ```
>
> 실시간(WebSocket) 주소는 `NHPLUG_BASE_URL` 에서 **자동으로 유도**되므로 따로 설정하지 않아도 됩니다.

## 환경변수

| 변수 | 설명 |
|---|---|
| `NHPLUG_APP_KEY` / `NHPLUG_APP_SECRET` | 발급받은 앱키/시크릿 (`APP_KEY`/`APP_SECRET` 도 허용) |
| `NHPLUG_BASE_URL` | 호출 대상. 기본 `https://api.nhplug.com:8443`(운영) · 교육·시뮬레이션은 `https://moapi.nhplug.com:8443` |
| `NHPLUG_AUTH_URL` | 토큰 발급 URL. 기본 `https://api.nhplug.com:8443`(운영 전용 — moapi 미제공) |
| `NHPLUG_DEFAULT_ACCOUNT` | 잔고 샘플 등에서 사용할 기본 계좌번호 |
| `NHPLUG_INSTRUMENTS_BASE` | 종목마스터(.mst) 다운로드 기준 URL. 기본 `https://www.nhplug.com/instruments` · **N2 는 `https://www.n2plug.com/instruments`** |
| `NHPLUG_INSTRUMENTS_CACHE_DIR` | 종목마스터 캐시 위치. 기본 `~/.nhplug/instruments/` (`.mst` · `.h` 공용) |
| `NHPLUG_HEADERS_REMOTE` | `0` 이면 구조체(`.h`)를 포털에서 받지 않고 패키지 폴백만 사용. 사내망·오프라인용 |
| `NHPLUG_WS_URL` | 실시간 WebSocket 주소를 직접 지정. 없으면 `NHPLUG_BASE_URL` 호스트·`tr_cd` 에서 자동 유도 |
| `NHPLUG_WS_MAX_KEYS` | 세션당 실시간 등록 수. 기본·상한은 [서버 한도](docs/realtime_channels.md#서버-한도) (**낮추는 것만** 가능) |
| `NHPLUG_WS_MAX_SESSIONS` | 동시 WebSocket 세션. 기본·상한은 [서버 한도](docs/realtime_channels.md#서버-한도) (**낮추는 것만** 가능) |
| `NHPLUG_WS_SUBSCRIBE_RATE` | 구독 전송 속도(초당). 기본·상한 `10` (**낮추는 것만** 가능) |
| `NHPLUG_ALLOW_HOSTS` | 사내 검증 서버 등 **허용 호스트 추가**(쉼표 구분). 보통 설정하지 않습니다 |
| `NHPLUG_RATE_LIMIT` | REST 자동 스로틀(초당 호출 수). 기본 `4` · 상한 `5` · `0` 이면 끔 |

### 🔒 주소 오타는 호출 전에 막힙니다

`NHPLUG_BASE_URL`·`NHPLUG_AUTH_URL` 은 **허용된 호스트만** 통과합니다.

```
api.nhplug.com  ·  moapi.nhplug.com  ·  api.n2plug.com  ·  moapi.n2plug.com
```

한 글자만 틀려도 앱키·시크릿이 그대로 전송되기 때문에, 호출하기 전에 막고 무엇이 잘못됐는지 알려줍니다.

```
NHPLUG_BASE_URL 의 호스트 'moapi.nhplg.com' 는 허용되지 않습니다.
  혹시 'moapi.nhplug.com' 인가요?
  허용: api.nhplug.com, moapi.nhplug.com, api.n2plug.com, moapi.n2plug.com
```

`http://`(평문)와 경로가 붙은 주소(`…:8443/krstock`)도 같이 막습니다. 사내 검증 서버가 있다면 `NHPLUG_ALLOW_HOSTS=stg.example.com` 으로 추가하세요.

## 계좌구분(`acct_type`) — 환경에 맞는 계좌 고르기

계좌목록(`/n2/acctinfo`)은 **여러 구분의 계좌를 섞어서** 내려줍니다. 계좌구분이 사용 환경을 결정합니다.

| `acct_type` | 용도 | 사용 도메인 |
|---|---|---|
| `01` | 🔴 운영 (일반) | `api.nhplug.com:8443` |
| `02` | 🔴 운영 (주문대리인) | `api.nhplug.com:8443` |
| `03` | 🟢 모의투자 | `moapi.nhplug.com:8443` |

> ⚠️ **운영 도메인에 `03` 계좌를, 모의투자 도메인에 `01`·`02` 계좌를 쓰면 실패합니다.** 목록의 첫 계좌를 그대로 쓰지 마세요.

**설치해서 쓰는 경우** — 계좌목록을 받아 `acct_type` 으로 직접 거르면 됩니다.

```python
from nhplug import call, get_base_url

LIVE = {"01", "02"}          # 운영 전용 · 03 = 모의투자 전용
env_is_live = not get_base_url().split("//")[-1].startswith("moapi")

accounts = call("/n2/acctinfo", {}).get("Output_0", [])
usable = [a for a in accounts
          if (a.get("acct_type") in LIVE) == env_is_live]
```

**저장소를 clone 한 경우** — 같은 판정을 해주는 샘플이 있습니다(`usable_accounts()` · `current_env()`).

```bash
python snippets/common/list_accounts/list_accounts.py   # 계좌별 환경·사용가능 여부 표로 출력
```

> `snippets/` 는 패키지(`pip install nhplug`)에 포함되지 않습니다. 저장소를 받아야 실행됩니다.

## 오류 처리 · 토큰 캐시

```python
from nhplug import call, NhplugError

try:
    data = call("/krstock/quote/v1/currentPrice", {"iem_cd": "005930", "market_cd": "KRX"})
except NhplugError as e:
    print(e.category, e.code, e.message)   # rate_limit / auth / network / http / config
    print(e.raw)                           # 서버 응답 본문 원문
```

### 🔴 SDK 는 성공/실패를 판정하지 않습니다 — `rsp_msg` 를 읽으세요

판정 기준은 **HTTP 상태코드 하나**입니다.

| HTTP | SDK 동작 |
|---|---|
| **200** | 응답 본문을 **그대로** 돌려줍니다. 예외 없음 |
| **200 아님** | `NhplugError` — 서버 본문을 `.raw` 에 **그대로** 담아 올립니다 |

```python
from nhplug import call, status_of

data = call("/krstock/quote/v1/currentPrice", {"iem_cd": "005930", "market_cd": "UNT"})

rsp_cd, rsp_msg = status_of(data)       # 꺼내 줄 뿐, 판정하지 않습니다
print(rsp_msg)                          # 서버가 보낸 문장 그대로

price = (data.get("Output_0") or {}).get("stck_prpr")
if price is None:                       # 기대한 값이 왔는지는 직접 확인
    print("⚠️ 현재가가 없습니다. 위 rsp_msg 를 보세요.")
```

**왜 판정하지 않나요?** **같은 `rsp_cd` 값이 API 에 따라 정상일 수도 오류일 수도 있습니다.**
어떤 코드 목록도 전수가 될 수 없고, SDK 가 판정하면 **정상 응답을 실패로(또는 그 반대로) 잘못 알립니다.**
그래서 `rsp_cd`·`rsp_msg` 를 해석하지 않고 가공 없이 전달합니다.

> ⚠️ `if rsp_cd == "00000":` 처럼 코드값을 하드코딩하지 **말 것.** 다른 API 로 옮기는 순간 틀립니다.
> **`rsp_msg` 문장을 읽고 판단하세요.** 규약 정본은 [llms.txt](https://www.nhplug.com/llms.txt) (N2: [n2plug.com/llms.txt](https://www.n2plug.com/llms.txt)) 의 「성공 판정」 절입니다.

> 🔴 **주문처럼 되돌릴 수 없는 처리 전에는 직전 응답의 `rsp_msg` 를 반드시 확인하세요.**
> SDK 가 막아 주지 않습니다 — 실패한 조회 뒤에 주문이 나가는 흐름을 만들지 마세요.

**0.4.0 변경** — `is_success()`·`success_codes()`·`NHPLUG_SUCCESS_CODES`·`category="business"` 가 **없어졌습니다.**
HTTP 200 응답은 더 이상 예외가 되지 않습니다. `except NhplugError` 로 업무 실패를 잡고 있었다면 위 방식으로 바꿔 주세요.

### 토큰 캐시 · 재발급 · 유량 초과

- **토큰은 24시간 유효하며 `~/.nhplug/token-*.json` 에 캐시**되어 스크립트를 여러 번 실행해도 **재발급하지 않습니다**(재발급 1회 = 보안 알림 1건).
  - 파일 권한은 **OS 기본값**을 따릅니다(별도 `chmod` 없음). 공용 계정·공유 서버에서는 `NHPLUG_TOKEN_CACHE_DIR` 로 접근이 제한된 경로를 지정하거나 `NHPLUG_TOKEN_CACHE=0` 으로 끄세요.
  - 끄기: `NHPLUG_TOKEN_CACHE=0` · 위치 변경: `NHPLUG_TOKEN_CACHE_DIR`
  - 재발급은 **401(토큰 무효)** 일 때만 합니다. `429` 재시도에는 기존 토큰을 그대로 사용합니다.
- **429(호출 유량 초과)** 는 자동 재시도하지 않고 `category="rate_limit"` 예외로 알립니다. 다만 아래 **자동 스로틀**이 걸려 있어 정상 사용에서는 잘 나지 않습니다.

## 🔴 정규장 / 전체장 — 빠뜨리면 실패하는 필수 파라미터

KRX 거래시간이 연장돼(명세 **260911**) 정규장외 시세가 섞이게 됐습니다. 그래서 **어느 시간대 기준으로
볼지**를 호출할 때 지정해야 합니다. 아래 6개 API 는 이 값이 **필수**입니다.

| 파라미터 | 값 | 필수인 API |
|---|---|---|
| **`view_main_yn`** | `Y` 정규장 · `N` 전체장(정규장+정규장외) | `currentDaily` · `currentExecution` · `period` |
| **`aly_qut_cd`** | `1` 정규장 · `2` 전체장 | `balance` · `assetStatus` · `realizedPnl` |

```python
call("/krstock/inquiry/v1/balance", {
    "act_no": act_no, "bnc_bse_cd": "5", "ltg_aot_dit_cd": "9", "aet_bse": "2",
    "qut_dit_cd": "UNT",   # 어느 **시장**의 시세 (UNT/KRX/NXT)
    "aly_qut_cd": "1",     # 어느 **시간대**의 시세 (1=정규장) ← 필수
})
```

> ⚠️ **`qut_dit_cd` 와 혼동하지 마세요.** 두 값은 **다른 축**이고 **둘 다** 넣어야 합니다.
> `qut_dit_cd`=시장(통합/KRX/NXT) · `aly_qut_cd`=시간대(정규장/전체장).

**기존 동작을 그대로 유지하려면 정규장(`Y`/`1`)** 을 쓰세요. 전체장으로 바꾸면 시간외 체결이 섞여
평가금액·일자별 시세가 달라집니다. SDK 의 스니펫·예제는 모두 정규장을 기본값으로 둡니다.

`currentPrice`(현재가)는 **입력이 바뀌지 않았습니다.** 대신 응답에 정규장 기준값이 추가됐습니다 —
`main_cls_prpr`·`main_cls_vrss_sign`·`main_cls_vrss`·`main_cls_ctrt`·`market_status`,
그리고 NXT VI 예상가 `nxt_vi_antc_sdpr`·`nxt_vi_antc_mxpr`·`nxt_vi_antc_llam`.

실시간 체결가(`oc`·`nc`·`mc`)에도 같은 목적의 필드가 붙었습니다 — [docs/realtime_channels.md](docs/realtime_channels.md) 참조.

## 호출 유량 — 자동으로 조절됩니다

실측 한도가 **초당 5회** 수준이라, `call()` 이 **초당 4회**로 자동 스로틀합니다. 직접 `sleep` 을 넣지 않아도 됩니다.

```python
for code in codes:                 # 200종목을 그냥 돌려도 429 가 나지 않습니다
    call("/krstock/quote/v1/currentPrice", {"iem_cd": code, "market_cd": "UNT"})
```

| 설정 | 값 |
|---|---|
| 기본 | 초당 **4회** |
| 상한 | 초당 **5회** (실측 한도. 넘겨 설정하면 5로 깎고 경고) |
| 변경 | `NHPLUG_RATE_LIMIT=2` |
| 끄기 | `NHPLUG_RATE_LIMIT=0` — **권장하지 않습니다**(429 발생) |

슬라이딩 1초 창 방식이라 균등 대기가 아니라 **실제로 넘칠 때만** 기다립니다. 스레드 안전합니다.

## 연속조회(`cts`) — 목록이 여러 페이지로 옵니다

연속조회 키는 응답 **헤더** `cts` · `cts_flag` 로 옵니다. **본문만 보면 놓칩니다.**
헤더 없이 응답코드(`00165`·`00218` · 모의투자 `XA109`)로만 알리는 API 도 있습니다.

SDK 는 헤더를 보고, 없으면 응답코드와 본문(`ctsz*`, 구 명세 필드 — 2026-09 명세에서 삭제)도 확인합니다.
어느 쪽으로 오든 동작합니다.

**전체를 순회할 때 — `paginate()`**

```python
from nhplug import paginate

for page in paginate("/krstock/…", {"act_no": "12345678901"}):
    for row in page.get("Output_0", []):
        print(row)
```

종료 판정·다음 키 전달·무한루프 방지가 모두 들어 있습니다. 호출 간격도 위 스로틀이 처리합니다.

**한 페이지씩 직접 다룰 때 — `want_meta=True`**

```python
from nhplug import call

data, meta = call("/krstock/…", {"act_no": "…"}, want_meta=True)
meta.cts         # 다음 페이지 키 (헤더 → 본문 순으로 탐색)
meta.cts_flag    # "Y" 다음 있음 / "N" 마지막
meta.cts_source  # 키를 어디서 찾았나 — "header" / "body"
meta.has_next    # 위를 종합한 판정
meta.headers     # 응답 헤더 전체

if meta.has_next:
    nxt, meta = call("/krstock/…", {"act_no": "…"},
                     cts=meta.cts, cts_flag=meta.cts_flag, want_meta=True)
```

> `want_meta` 를 주지 않으면 **기존과 똑같이 본문 dict** 만 돌려줍니다. 기존 코드는 그대로 동작합니다.

### 종료 판정 규칙 (실측)

| 조건 | 판정 |
|---|---|
| `cts` 가 비어 있음 | 종료 |
| `cts_flag == "N"` | 종료 |
| `cts_flag == "Y"` | 계속 |
| `cts_flag` 없음 + 키를 **본문**에서 찾음 | 계속 |
| `cts_flag` 없음 + 키가 **헤더** + `rsp_cd` 가 `00165`·`00218`·`XA109`(모의투자) | 계속 |
| 🔴 **`cts` 가 직전과 동일** | **즉시 종료** |

마지막 항목이 중요합니다. 같은 키를 다시 보내면 서버가 **같은 페이지를 계속** 주므로 무한루프가 됩니다. 정상 연속조회는 키가 매번 바뀌지만 **끝 2~3자만 다른 경우**가 있어 전체 문자열로 비교합니다.

```python
for page in paginate("/krstock/…", {...}, max_pages=20):   # 상한도 걸 수 있습니다
    ...
```

## 실시간 (WebSocket)

```python
from nhplug.realtime import subscribe

subscribe(["005930", "000660"], print, max_messages=10)   # 국내 체결가 통합(mc)
subscribe(["005930"], print, tr_cd="mb")                  # 국내 호가 통합
subscribe([], print, tr_cd="d2")                          # 체결통보 (tr_key 불필요)
```

접속 주소는 `NHPLUG_BASE_URL` 과 `tr_cd` 에서 자동으로 만들어집니다.

```
wss://api.nhplug.com:7070/websocket
```

> ⚠️ **경로 `/websocket` 이 필수**입니다. 직접 접속 코드를 짜신다면 빠뜨리지 마세요.

### 채널코드는 시장별로 다릅니다

REST 는 `market_cd` 파라미터로 시장을 고르지만, **실시간은 채널코드 자체가 갈립니다.**

| REST `market_cd` | 체결가 | 호가 | 예상체결 | 회원사 | 프로그램매매 |
|---|---|---|---|---|---|
| `KRX` | `oc` | `ob` | `oa` | `t1` | `t8` |
| `NXT` | `nc` | `nb` | `na` | `ng` | `nn` |
| **`UNT` 통합** | **`mc`** ← 기본 | `mb` | `ma` | `mg` | `mn` |

`oc` 를 쓰면 **NXT 체결이 오지 않습니다.** 오류 없이 데이터만 덜 옵니다.

### 포트 — 통보 채널은 해외라도 7070

| 대상 | 포트 |
|---|---|
| 국내 시세 (주식·파생·채권·금현물) | `7070` |
| **해외주식 시세** (`RH`·`rh`·`RC`·`rc`) | `7080` |
| **해외파생 시세** (`FH`·`fh`·`FC`·`fc`) | `7080` |
| **통보** (`d0`·`d1`·`d2`·`d3`·`de`·`dj`·`dk`·`dv`·`dn`) | **`7070`** — 국내·해외 공통 |
| 모의투자 | `17070` — 국내·해외 공통 · **통보 6종만** (`d0`·`d1`·`d2`·`d3`·`dj`·`dk`) |

> 해외파생 통보(`dk`·`dj`)를 7080 으로 보내면 **`WSS10006`** 이 납니다. SDK 가 `tr_cd` 로 자동 판별합니다.

> 🔴 **채널코드는 대소문자를 구분합니다.** 해외주식 지연채널 `rh`·`rc` 와 국내파생 지수옵션 **미니** `rH`·`rC`·`rE` 는 대소문자만 다르고 **포트가 다릅니다**(7080 / 7070). 코드에서 `tr_cd` 를 소문자로 바꾸지 마세요.

### `tr_key` 는 채널마다 넣는 값이 다릅니다

| 채널 | `tr_key` | 넣는 값 |
|---|---|---|
| 국내 시세 (`mc`·`ob`…) | `code` | 종목코드 `005930` |
| 시간외 (`e2`·`e4`·`e5`) | `ecn_code` | 시간외 코드 |
| **통보** (`d0`~`d3`…) | `userid` | 사용자ID 또는 **빈 값** |
| **해외주식 시세** (`RC`·`RH`) | `gicz15` | **GIC 15자리 — 티커 아님** |
| **해외파생 시세** (`FC`·`FH`) | `isym` | 해외파생 종목코드 (예: `ESU26`) |
| 채권지수 (`uB`) | `jisuid` | 지수ID |

### 서버 한도 — SDK 가 자동으로 지킵니다

`subscribe()` 가 알아서 처리하므로 **한도를 신경 쓰지 않아도 됩니다.**

- 종목이 세션당 한도를 넘으면 **나눠서 여러 세션**으로 구독
- 동시 세션 수를 넘지 않음(초과분은 앞 세션이 끝나면 이어서)
- 구독 전송 간격 제어
- 종료 시 `tr_type=2` 로 **등록 반납**

> 한도 값(동시 세션 · 세션당 등록 · 전송 속도)은 **[docs/realtime_channels.md](docs/realtime_channels.md#서버-한도)** 에 정리돼 있습니다.
> 서버가 강제하는 값이라 **환경변수로 올릴 수 없고** 낮추는 것만 가능합니다.

### 🔒 인증서 검증 오류(`CERTIFICATE_VERIFY_FAILED`)가 난다면

실거래 WebSocket(`:7070`·`:7080`)은 서버가 **중간 CA 를 보내지 않습니다.** `curl`·브라우저·Windows schannel 은 OS 인증서 저장소로 자동 보완해 성공하지만, 파이썬 기본 OpenSSL 검증은 실패할 수 있습니다(특히 macOS·Linux).

```bash
pip install "nhplug[tls]"      # truststore — OS 인증서 저장소 사용
```

설치만 하면 **자동으로 적용**됩니다. 코드 수정은 필요 없습니다.

> ⚠️ 검증을 끄는 방법(`CERT_NONE`)은 제공하지 않습니다. 중간자 공격에 그대로 노출됩니다.

> **구독 등록 응답(ACK)은 시세로 세지 않습니다.** 서버는 구독 직후
> `{"header":{"tr_type":"1","rsp_cd":"00000",…}}` 을 한 번 보내는데, SDK 가 이를 걸러내므로
> `max_messages=1` 이어도 **실제 시세 1건**을 받습니다. 등록이 실패하면(`WSS10015` 등) stderr 로 알립니다.
> 응답까지 보려면 `include_ack=True`.

> **통보 채널은 실제 주문이 발생할 때만** 내려옵니다. 조용하다고 연결이 잘못된 것은 아닙니다.
> 시세 채널도 **장 마감 시간에는 0건**이 정상입니다.

**전체 채널 목록(국내 21 · 해외 6)과 `tr_key` 대응표** → [`docs/realtime_channels.md`](docs/realtime_channels.md)

```bash
python snippets/krstock/realtime_execution/chk_realtime_execution.py       # 체결가 통합(mc)
python snippets/krstock/realtime_execution/chk_realtime_execution.py mb    # 호가
python snippets/krstock/realtime_execution/chk_realtime_execution.py d2    # 체결통보
```

접속 주소와 보낸 구독 메시지를 함께 출력하므로, **수신 0건일 때 무엇을 확인해야 하는지** 알 수 있습니다.

## ⚠️ 안전

- 기본 호출 대상은 **운영(api)**. 개발·교육·시뮬레이션은 **모의투자(`moapi`)** 로 전환하세요. 접근토큰은 운영 전용이라, moapi 호출에도 토큰은 api 에서 발급됩니다.
- 주문 샘플은 기본 **드라이런**입니다. 실주문은 `dry_run=False`로, 반드시 모의투자(`moapi`)에서 검증 후.
- 앱키/시크릿은 코드에 넣지 말고 `.env`로 관리(`.gitignore` 처리됨).

## AI IDE 로 개발하기

**[`templates/`](templates/README.md) — 프로젝트에 넣는 규칙 파일.** 규칙이 없으면 AI 가 필드명·성공 판정을 추측해 틀린 코드를 만듭니다.

| 도구 | 파일 | 위치 |
|---|---|---|
| Antigravity · Codex | [`AGENTS.md`](templates/AGENTS.md) | 프로젝트 루트 |
| Claude Code | [`CLAUDE.md`](templates/CLAUDE.md) | 프로젝트 루트 |
| **Cursor** | [`nhplug.mdc`](templates/cursor/nhplug.mdc) | **`.cursor/rules/`** |

```powershell
iwr -useb https://raw.githubusercontent.com/PLUG-OpenAPI/nhplug-sdk/main/templates/AGENTS.md -OutFile AGENTS.md
```

> ⚠️ Cursor 의 레거시 `.cursorrules` 는 **Agent 모드에서 무시됩니다.** `.cursor/rules/` 경로를 쓰세요.

- [Antigravity 로 바이브코딩하기](guides/antigravity.md) — 설치부터 첫 실행까지 절차

## 라이선스 · 문의

MIT · apisupport@nhsec.com

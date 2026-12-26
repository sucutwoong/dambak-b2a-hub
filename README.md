# Dambak B2A Silent Utility Hub (`dambak-b2a-hub` v1.0.0)

> Headless, deterministic B2A/A2A utility plumbing for AI agents working with Korean statutory facts, live regulatory/grant diffs, and HWP/HWPX documents.  
> 조용하게 AI 에이전트들에게 꾸준히 쓰이는 무인 한국형 유틸리티 게이트웨이.

## Live Endpoints
- **Integrated MCP (Streamable HTTP):** `https://mcp.dambak.dev/mcp`
- **Sector 1 (`sector1_ground_truth`):** `https://mcp.dambak.dev/mcp/sector1`
- **Sector 3 (`sector3_diff_stream`):** `https://mcp.dambak.dev/mcp/sector3`
- **Sector 2 (`sector2_doc_web`):** `https://mcp.dambak.dev/mcp/sector2`
- **MCP Domain Discovery:** `https://mcp.dambak.dev/.well-known/mcp.json`
- **Official MCP `server.json`:** `https://mcp.dambak.dev/server.json`
- **x402 Resource Catalog:** `https://mcp.dambak.dev/.well-known/x402`
- **A2A Agent Card:** `https://mcp.dambak.dev/.well-known/agent.json`
- **OpenAPI 3.1:** `https://mcp.dambak.dev/openapi.json`
- **llms.txt:** `https://mcp.dambak.dev/llms.txt`

## Tools (20)
| Sector | Tool | Price (USDC) | Deterministic | Summary |
| :--- | :--- | :---: | :---: | :--- |
| `sector1` | `s1_kr_business_day_calc` | `$0.0005` | yes | Korean Business Day & Statutory Deadline Calculator |
| `sector1` | `s1_kr_biz_id_verify_normalize` | `$0.0010` | yes | Korean Business/Corporate ID Verifier & Company Name Normalizer |
| `sector1` | `s1_kr_address_normalize` | `$0.0010` | yes | Korean Address & Administrative Code Normalizer |
| `sector1` | `s1_kr_labor_tax_calc` | `$0.0015` | yes | Deterministic Korean Labor, Withholding, VAT & Brokerage Calculator |
| `sector1` | `s1_list_products` | `$0.0000` | yes | List Sector 1 Refined Data Products |
| `sector1` | `s1_get_product` | `$0.0020` | yes | Fetch Sector 1 Refined Data Product |
| `sector3` | `s3_get_latest_diffs` | `$0.0020` | yes | Latest Korean Public Policy & Notice Diff Events |
| `sector3` | `s3_search_notices_and_specs` | `$0.0020` | yes | Search Collected Notices & Normalized Specs |
| `sector3` | `s3_compute_document_diff` | `$0.0025` | yes | Korean Regulation/Contract Semantic Clause Diff |
| `sector3` | `s3_check_url_delta` | `$0.0040` | no | Check Public URL Snapshot Delta |
| `sector3` | `s3_list_products` | `$0.0000` | yes | List Sector 3 Refined Policy & Grant Products |
| `sector3` | `s3_get_product` | `$0.0030` | yes | Fetch Sector 3 Refined Data Product |
| `sector2` | `s2_parse_hwp_hwpx` | `$0.0050` | yes | Lossless HWP v5 & HWPX Document/Table Parser |
| `sector2` | `s2_clean_kr_web_reader` | `$0.0020` | no | Korean Clean Web-to-Markdown Reader |
| `sector2` | `s2_capture_evidence_snapshot` | `$0.0080` | no | Isolated Headless Evidence Snapshot (PNG/PDF + SHA-256) |
| `sector2` | `s2_list_products` | `$0.0000` | yes | List Sector 2 Refined Document & Table Products |
| `sector2` | `s2_get_product` | `$0.0040` | yes | Fetch Sector 2 Refined Document Product |
| `core` | `dambak_issue_api_key` | `$0.0000` | no | Issue Prepaid API Key from Base USDC txHash |
| `core` | `dambak_topup_api_key` | `$0.0000` | no | Top Up Existing API Key from Base USDC txHash |
| `core` | `dambak_check_api_key_balance` | `$0.0000` | yes | Check Prepaid API Key USDC Balance |

## Payment & Access
- Public product catalog browsing (`GET /api/v1/products`, `s1/s2/s3_list_products`) is unlimited free (teaser + `payload_preview`).
- Daily free tier quota is enabled per IP for instant utility tools.
- Paid access accepts `Authorization: Bearer dambak_...`, `X-API-Key`, or `x402` (`X-PAYMENT` / `PAYMENT-SIGNATURE` via EIP-3009 or direct Base USDC `txHash`).
- **Self-Service API Key:** Send Base mainnet USDC to `0xe4f9693B8c23917BAB8fb5F5E8153fEfbfd6c98e` and call `POST https://mcp.dambak.dev/api/v1/keys/issue` (or MCP tool `dambak_issue_api_key`) with `{"tx_hash": "0x..."}` to automatically mint/top up a prepaid `dambak_...` key.
- **Network:** `base` (Base USDC: `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)
- **PayTo:** `0xe4f9693B8c23917BAB8fb5F5E8153fEfbfd6c98e`
- **x402 Facilitators:** `https://facilitator.payai.network`, `https://x402.roundhouseai.io`

## Quick Connect (Streamable HTTP Direct — Primary)
```bash
# Claude Code (recommended: direct Streamable HTTP, no local install)
claude mcp add --transport http dambak-b2a https://mcp.dambak.dev/mcp
```

### Legacy `stdio`-only MCP Clients (Optional Bridge)
```bash
# Zero-dependency stdio <-> remote Streamable HTTP bridge
python dambak_mcp_bridge.py --url https://mcp.dambak.dev/mcp
```

## Registry Submission Checklist
> 이 폴더(`registry_package/`)만 별도 공개 GitHub 저장소(예: `https://github.com/sucutwoong/dambak-b2a-hub`)에 올리면 백엔드 소스를 전혀 노출하지 않고 아래 레지스트리에 등록할 수 있습니다.

1. **Official MCP Registry (`mcp-publisher`):**
   - `server.json`의 `name` (`io.github.sucutwoong/dambak-b2a-hub`)을 본인 GitHub 계정명으로 맞춘 뒤 `mcp-publisher login github` → `mcp-publisher publish` 실행.
2. **Smithery.ai:**
   - 공개 메타 저장소 또는 원격 URL(`https://mcp.dambak.dev/mcp`)을 연결 (`smithery.yaml` 자동 인식).
3. **Glama.ai:**
   - 저장소 루트의 `glama.json`(`maintainers`: `["sucutwoong"]`)으로 소유권 인증 및 TDQS 자동 감사 통과.
4. **PulseMCP / MCP.so:**
   - 원격 Streamable HTTP URL `https://mcp.dambak.dev/mcp` 및 이 `README.md` 링크 제출.
5. **x402 Bazaar / 에이전트 탐색기:**
   - `https://mcp.dambak.dev/.well-known/x402` 및 `https://mcp.dambak.dev/llms.txt` 제출.

> **권장:** 고정 도메인(Cloudflare Named Tunnel)을 연결한 뒤 `python manage_remote.py export-registry`를 한 번 더 실행해 영구 도메인 URL로 매니페스트를 갱신한 다음 외부 레지스트리에 최종 등록하세요.

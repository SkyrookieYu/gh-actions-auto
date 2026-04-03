# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 專案概述

使用 JWT 認證的 FastAPI API 服務。目前存在已知 bug：`/users` endpoint 缺少認證錯誤處理，導致未帶 Authorization header 時回傳 500 而非 401。

## 虛擬環境

本專案使用名為 `github-actions-practice-1` 的虛擬環境。執行指令前請先確認該環境已啟用（檢查 `$VIRTUAL_ENV`），不要假設用 `.venv`。

## 常用指令

```bash
# 啟動開發伺服器
uvicorn app.main:app --reload

# 執行所有測試
python3 -m pytest tests/ -v

# 執行單一測試
python3 -m pytest tests/test_users.py::test_users_without_auth_should_return_401 -v
```

## 架構

- `app/main.py` — FastAPI 應用程式進入點，包含所有路由與 JWT 認證邏輯
- `tests/test_users.py` — 使用 httpx `AsyncClient` + `ASGITransport` 進行非同步 API 測試（pytest-asyncio）

認證流程：endpoint 從 `Authorization: Bearer <token>` header 取得 JWT，透過 `get_current_user()` 以 HS256 解碼驗證。

## Git Conventions

- 使用 Conventional Commits：fix:, feat:, docs:, refactor:
- 標題行用英文，72 字元以內
- 建 PR 時，描述要包含：修了什麼、怎麼測試、有沒有 breaking changes
- commit 前先跑 `pytest tests/ -x`


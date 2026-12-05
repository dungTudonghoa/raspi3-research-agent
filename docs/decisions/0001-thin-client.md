# ADR 0001 — Raspberry Pi cloud Q&A only

Status: Accepted after PR comments, 2026-12-05.

## Decision
Pi 3B chỉ cung cấp một API hỏi–đáp Python có xác thực; model suy luận trên cloud. Không có PDF, YouTube, NotebookLM, RAG, voice hay local LLM.

## Why
Pi 3B có 1 GB RAM; người dùng chỉ cần demo hỏi–đáp. Tách model lên cloud giảm chi phí phần cứng và độ phức tạp cài đặt.

## Consequences
Cần Internet, API key và quota còn hiệu lực. Human kiểm tra tốc độ/RAM thực trên Pi; CI không chứng minh được hiệu năng thiết bị.

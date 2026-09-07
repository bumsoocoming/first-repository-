# prototypes — 실행 코드

아이펠톤 기간에 팀이 만든 코드와, 그때 **가져다 쓴 외부 라이브러리**가 함께 있습니다.
어느 쪽인지 아래 표에 구분해 뒀습니다.

논문의 분석 대상인 Panelogue 토론 로그는 `analysis/` 와 `experiments/` 에 있습니다.

## 팀이 만든 것

| 폴더 | 내용 |
|---|---|
| `cheonggang-mas/` | 청강 멀티에이전트 시스템. 시나리오 · 템플릿 · 출력 샘플 포함 |
| `persona-meeting/` | 페르소나 회의 배포판 — 로그 포함 |
| `omnivoice-app/` | OmniVoice 를 불러다 쓰는 응용 앱 (아래 라이브러리 위에 얹은 것) |
| `API_설치안내.md` | 팀원용 API 키 설정 안내 |

## 가져다 쓴 것 — 팀 작업물이 아닙니다

| 폴더 | 출처 |
|---|---|
| `omnivoice/` | **k2-fsa/OmniVoice** — Zhu, Han 외. 다국어 zero-shot TTS 라이브러리.<br>[arXiv:2604.00688](https://arxiv.org/abs/2604.00688) · [Hugging Face](https://huggingface.co/k2-fsa/OmniVoice)<br>라이선스와 저자 표기는 `omnivoice/LICENSE` 와 `omnivoice/README.md` 에 원본 그대로 있습니다. |

`omnivoice/` 안의 학습·파인튜닝 코드(`lora_finetuning.md`, `run_finetune_lora.sh` 등)는
**원저자들의 것이며 본 연구에서 모델을 학습시킨 기록이 아닙니다.**
Panelogue 연구는 모델 학습 없이 프롬프트 수준에서 진행했습니다.

## 비밀값 처리

- **`.env` 파일은 넣지 않았습니다.** 실제 키가 들어 있었습니다.
- `persona-meeting/.env.example` 에는 실제 키가 들어가 있어서 `[REDACTED]` 로 지우고 넣었습니다.
  원래 `.env.example` 은 자리표시자만 있어야 하는 파일입니다.
- 각 프로토타입을 돌리려면 `.env` 를 직접 만들어야 합니다.

```
OPENROUTER_API_KEY=발급받은_키
```

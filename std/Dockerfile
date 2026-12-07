# Supertonic STD (CPU)
# STD stays CPU. Do NOT add CUDA here. FAT is separate.
# Uses owner supertonic v3, ONNX Runtime, CPUExecutionProvider default.
# Server: POST /v1/audio/speech (OpenAI), POST /v1/tts, GET /health, port 8000
# CG PRIMARY, internet SECONDARY only when CG_AVAILABLE=0 bootstrap.
# Local pool seragam: .cg-local-pool untuk semua bahasa.
ARG CG_VERSION=1.0.0
ARG CG_AVAILABLE=0
FROM python:3.12-slim
ARG CG_VERSION
ARG CG_AVAILABLE
LABEL maintainer="xchaix74"
LABEL version="${CG_VERSION}"
LABEL description="Supertonic STD CPU - Supertonic v3 TTS, ONNX, OpenAI compatible"
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV SUPERTONIC_CACHE_DIR=/app/assets
ENV SUPERTONIC_LOG_LEVEL=INFO
COPY .cg-local-pool/ /tmp/cg-wheels/
COPY requirements.txt /tmp/requirements.txt
RUN if [ "${CG_AVAILABLE}" = "1" ]; then \
      echo "CG PRIMARY: CG_AVAILABLE=1, pip --no-index only, no internet fallback."; \
      if ls /tmp/cg-wheels/*.whl 1>/dev/null 2>&1; then \
        echo "CG PRIMARY: pip install from /tmp/cg-wheels"; \
        pip install --no-index --find-links /tmp/cg-wheels -r /tmp/requirements.txt; \
        echo "CG PRIMARY: pip OK"; \
      else \
        echo "CG FAIL: CG_AVAILABLE=1 but no .whl in /tmp/cg-wheels. Stop build. Fix CG closure first."; \
        exit 1; \
      fi; \
    else \
      echo "BOOTSTRAP: CG_AVAILABLE=0, internet pip allowed."; \
      if ls /tmp/cg-wheels/*.whl 1>/dev/null 2>&1; then \
        echo "BOOTSTRAP: wheels found, pip --no-index first."; \
        pip install --no-index --find-links /tmp/cg-wheels -r /tmp/requirements.txt || pip install --no-cache-dir -r /tmp/requirements.txt; \
      else \
        echo "BOOTSTRAP: no CG wheels, pip internet from requirements.txt."; \
        pip install --no-cache-dir -r /tmp/requirements.txt; \
      fi; \
    fi
WORKDIR /app
COPY supertonic/ /app/supertonic/
COPY assets/ /app/assets/
COPY app_main.py /app/app_main.py
EXPOSE 8000
CMD ["python3", "-u", "app_main.py"]

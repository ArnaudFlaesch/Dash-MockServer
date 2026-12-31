FROM python:3.15.2-alpine3.23@sha256:32f06114a111c2467804d06194c5584f16804a78cfaf427fb1fcbb0b3391d0f1

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
RUN adduser --system --no-create-home dockeruser

# Dependencies first, so that editing the code or the mocks keeps this layer cached
COPY requirements.txt .
RUN pip3 install --no-cache-dir --require-hashes --only-binary :all: -r requirements.txt
COPY app.py .
COPY static static

USER dockeruser
EXPOSE 5000
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD wget -q -O /dev/null http://127.0.0.1:5000/ || exit 1
CMD ["python3", "-m", "flask", "--app", "app", "run", "--host=0.0.0.0"]

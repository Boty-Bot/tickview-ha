FROM python:3.12-slim-bookworm
ARG BUILD_ARCH
ARG BUILD_VERSION
ARG TICKVIEW_REF=main
LABEL io.hass.type="addon" io.hass.arch="${BUILD_ARCH}" io.hass.version="${BUILD_VERSION}"
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1 TICKVIEW_DATA_DIR=/data/tickview
RUN apt-get update && apt-get install -y --no-install-recommends git nginx ca-certificates libgomp1 && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/tickview
RUN git clone --depth 1 --branch "$TICKVIEW_REF" https://github.com/svopex/TickView.git . \
    && git rev-parse HEAD > /opt/tickview-revision \
    && rm -rf .git
COPY patch_upstream.py /opt/patch_upstream.py
RUN python /opt/patch_upstream.py && pip install --no-cache-dir -r requirements.txt && pip check
COPY nginx.conf /etc/nginx/nginx.conf
COPY run.sh /run.sh
RUN chmod 755 /run.sh && python -m compileall -q main.py tickview && nginx -t
CMD ["/run.sh"]

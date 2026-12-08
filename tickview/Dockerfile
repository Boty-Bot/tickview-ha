FROM python:3.12-slim-bookworm
ARG BUILD_ARCH
ARG BUILD_VERSION
ARG TICKVIEW_REF=8056c2f193ebdfdf64c2223ac44e1ebc7756013a
LABEL io.hass.type="addon" io.hass.arch="${BUILD_ARCH}" io.hass.version="${BUILD_VERSION}"
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1 TICKVIEW_DATA_DIR=/data/tickview
RUN apt-get update && apt-get install -y --no-install-recommends git nginx ca-certificates libgomp1 && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/tickview
RUN git init . \
    && git remote add origin https://github.com/svopex/TickView.git \
    && git fetch --depth 1 origin "$TICKVIEW_REF" \
    && git checkout --detach FETCH_HEAD \
    && test "$(git rev-parse HEAD)" = "$TICKVIEW_REF" \
    && git rev-parse HEAD > /opt/tickview-revision \
    && rm -rf .git
COPY patch_upstream.py /opt/patch_upstream.py
COPY mobile.css /opt/ha-mobile.css
COPY mobile.js /opt/ha-mobile.js
COPY ha_de.py /opt/ha_de.py
COPY test_ha_de.py /opt/test_ha_de.py
COPY ha_notify.py /opt/ha_notify.py
COPY ha_notify_dialog.py /opt/ha_notify_dialog.py
COPY test_ha_notify.py /opt/test_ha_notify.py
RUN python /opt/patch_upstream.py && pip install --no-cache-dir -r requirements.txt && pip check
COPY nginx.conf /etc/nginx/nginx.conf
COPY run.sh /run.sh
RUN chmod 755 /run.sh && python -m compileall -q main.py tickview && PYTHONPATH=/opt/tickview python /opt/test_ha_de.py && PYTHONPATH=/opt/tickview python /opt/test_ha_notify.py && nginx -t
CMD ["/run.sh"]

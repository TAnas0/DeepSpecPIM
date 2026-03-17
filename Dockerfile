FROM odoo:18.0

USER root
COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --break-system-packages --no-cache-dir -r /tmp/requirements.txt

# Debugger
RUN pip3 install --break-system-packages --no-cache-dir debugpy

USER odoo

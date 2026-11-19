# Lab 4 - JupyterLab on top of the official Spark image used by the cluster.
# Same Spark, Java and Python versions as the workers : required for PySpark.
FROM apache/spark:4.1.3-scala2.13-java17-python3-ubuntu

USER root

# 1. JupyterLab (pip3 is normally present in the python3 variant of the image)
RUN if ! command -v pip3 > /dev/null; then \
        apt-get update && apt-get install -y --no-install-recommends python3-pip && rm -rf /var/lib/apt/lists/*; \
    fi \
 && (pip3 install --no-cache-dir jupyterlab || pip3 install --no-cache-dir --break-system-packages jupyterlab)

# 2. Make the PySpark shipped with Spark importable from a plain "python3" (no pip install of pyspark)
RUN SITE=$(python3 -c "import site; print(site.getsitepackages()[0])") \
 && echo "/opt/spark/python" > "$SITE/pyspark.pth" \
 && ls /opt/spark/python/lib/py4j-*-src.zip >> "$SITE/pyspark.pth"

ENV PYSPARK_PYTHON=python3
WORKDIR /work
EXPOSE 8888 4040

# No token / password : the lab runs on your own machine only.
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root", \
     "--IdentityProvider.token=", "--ServerApp.root_dir=/work"]

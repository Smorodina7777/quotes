# Базовый образ Spark от Apache
FROM apache/spark-py:v3.2.1

# Переключаемся на пользователя root для выполнения команд с правами суперпользователя
USER root

# Установка Python и pip
RUN apt-get clean && \
    mkdir -p /var/lib/apt/lists/partial && \
    apt-get update && apt-get install -y python3-pip wget openjdk-11-jdk

# Установка Jupyter Notebook
RUN pip3 install jupyter

# Установка Hive вручную
RUN wget https://archive.apache.org/dist/hive/hive-3.1.2/apache-hive-3.1.2-bin.tar.gz && \
    tar -xzf apache-hive-3.1.2-bin.tar.gz && \
    mv apache-hive-3.1.2-bin /opt/hive && \
    rm apache-hive-3.1.2-bin.tar.gz

# Установка Hadoop
RUN wget https://archive.apache.org/dist/hadoop/common/hadoop-3.3.1/hadoop-3.3.1.tar.gz && \
    tar -xzf hadoop-3.3.1.tar.gz && \
    mv hadoop-3.3.1 /opt/hadoop && \
    rm hadoop-3.3.1.tar.gz

# Установка переменных среды для Hive и Hadoop
ENV HIVE_HOME=/opt/hive
ENV HADOOP_HOME=/opt/hadoop
ENV PATH=$PATH:$HIVE_HOME/bin:$HADOOP_HOME/bin

# Создание файла hive-site.xml
RUN mkdir -p /opt/hive/conf && \
    echo '<configuration>' > /opt/hive/conf/hive-site.xml && \
    echo '    <property>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <name>javax.jdo.option.ConnectionURL</name>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <value>jdbc:derby:;databaseName=metastore_db;create=true</value>' >> /opt/hive/conf/hive-site.xml && \
    echo '    </property>' >> /opt/hive/conf/hive-site.xml && \
    echo '    <property>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <name>javax.jdo.option.ConnectionDriverName</name>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <value>org.apache.derby.jdbc.EmbeddedDriver</value>' >> /opt/hive/conf/hive-site.xml && \
    echo '    </property>' >> /opt/hive/conf/hive-site.xml && \
    echo '    <property>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <name>javax.jdo.option.ConnectionUserName</name>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <value>APP</value>' >> /opt/hive/conf/hive-site.xml && \
    echo '    </property>' >> /opt/hive/conf/hive-site.xml && \
    echo '    <property>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <name>javax.jdo.option.ConnectionPassword</name>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <value>mine</value>' >> /opt/hive/conf/hive-site.xml && \
    echo '    </property>' >> /opt/hive/conf/hive-site.xml && \
    echo '    <property>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <name>datanucleus.schema.autoCreateAll</name>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <value>true</value>' >> /opt/hive/conf/hive-site.xml && \
    echo '    </property>' >> /opt/hive/conf/hive-site.xml && \
    echo '    <property>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <name>hive.metastore.warehouse.dir</name>' >> /opt/hive/conf/hive-site.xml && \
    echo '        <value>/user/hive/warehouse</value>' >> /opt/hive/conf/hive-site.xml && \
    echo '    </property>' >> /opt/hive/conf/hive-site.xml && \
    echo '</configuration>' >> /opt/hive/conf/hive-site.xml

# Копируем все файлы из текущей директории в контейнер
COPY . /opt/workspace

# Создаем рабочую директорию
WORKDIR /opt/workspace

# Открытие портов для доступа
EXPOSE 8888 8088 10000

# Устанавливаем путь для временных файлов Jupyter
ENV JUPYTER_RUNTIME_DIR=/opt/workspace/.local/share/jupyter/runtime

# Запуск Jupyter Notebook при старте контейнера
CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--port=8888", "--allow-root"]
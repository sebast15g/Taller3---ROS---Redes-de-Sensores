# 🛰️ Taller 3 – Redes de Sensores  
**Integración de ROS2, Arduino, InfluxDB y Grafana usando contenedores Docker**

Este proyecto implementa un sistema distribuido de adquisición y visualización de datos de sensores utilizando ROS2, una placa Arduino, y herramientas de monitoreo en contenedores Docker (InfluxDB y Grafana).  

El objetivo es construir una red de sensores donde los datos son capturados desde hardware físico (Arduino), procesados en nodos ROS2 y almacenados en una base de datos temporal para luego ser graficados en un panel dinámico.

---

## 📂 Estructura del proyecto

| Carpeta / Archivo | Descripción |
|--------------------|-------------|
| **nodes/** | Contiene los nodos en Python que publican y suscriben datos mediante ROS2. |
| **monitor_sensor.py** | Nodo que recibe los datos desde el microcontrolador y los publica en un tópico de ROS2. |
| **processor_grafana_node.py** | Nodo que procesa los mensajes, los almacena en InfluxDB y los prepara para visualización en Grafana. |
| **arduino/cap_datos.ino** | Código del Arduino que toma las lecturas del sensor y las envía por puerto serial. |
| **docker-compose.yml** | Archivo de orquestación que lanza todos los contenedores interconectados (ROS2, InfluxDB, Grafana). |

---

## ⚙️ Contenedores utilizados

| Contenedor | Imagen base | Descripción funcional |
|-------------|-------------|-----------------------|
| **ros2_sniff_taller3** | `sebast15g/ros2_sniff_taller3:t3` | Nodo ROS2 que realiza la lectura serial desde el Arduino y los publica hacia la red ROS2. |
| **ros2_sub_monitor** | `sebast15g/ros2_sub_monitor:t3` | Nodo ROS2 encargado de monitorear y recibir datos de los tópicos publicados (USADO PARA VERIFICAR COMUNICACION CON QOS). |
| **influxdb** | `sebast15g/influxdb:2.7-t3` | Base de datos temporal (Time Series DB) donde se almacenan las mediciones de los sensores. |
| **grafana** | `sebast15g/grafana:latest-t3` | Plataforma de visualización conectada a InfluxDB, utilizada para crear paneles dinámicos con las mediciones. |

> 🔗 **Links a Docker Hub:**
> - [ros2_sniff_taller3]([https://hub.docker.com/r/sebast15g/ros2_sniff_taller3](https://hub.docker.com/repository/docker/sebast15g/ros2_sniff_taller3/general))
> - [ros2_sub_monitor](https://hub.docker.com/repository/docker/sebast15g/ros2_sub_monitor/general)
> - [influxdb](https://hub.docker.com/repository/docker/sebast15g/influxdb/general)
> - [grafana]([https://hub.docker.com/r/sebast15g/grafana](https://hub.docker.com/repository/docker/sebast15g/grafana/general))

---

## 🔌 Conexión del Arduino mediante USBIPD (muy importante)

Antes de levantar los contenedores, es fundamental **exponer el puerto USB del Arduino** al entorno Docker (especialmente si trabajas en Windows con WSL2).  
Esto se hace con el servicio **usbipd-win**.

1. Conectar el Arduino y verifica el puerto:
    usbipd list

    usbipd attach --wsl --busid 1-5

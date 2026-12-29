# Volti Subito

App en Python que escucha por el micro a alguien tocando, sigue la partitura y pasa la página sola.

*Volti subito* (V.S.) es lo que se escribe en las partituras para decir «pasa la página rápido».

**Estado:** en desarrollo, fase 1 de 7 (traductor de hercios a nota).

## Preparar el entorno (Windows, Python 3.13)

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Probar el traductor

```powershell
python traductor.py
python pruebas.py
```

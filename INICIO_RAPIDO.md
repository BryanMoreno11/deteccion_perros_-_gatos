# 🚀 Inicio Rápido

## Instalación (Solo la primera vez)

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Verificar instalación
python test_setup.py
```

## Iniciar la Aplicación

### Opción 1: Inicio Automático (Windows)
```bash
# Doble clic en:
start_app.bat
```

### Opción 2: Inicio Manual

#### Terminal 1 - Backend:
```bash
python backend_run.py
```

#### Terminal 2 - Frontend:
```bash
python frontend_run.py
```

### Opción 3: Inicio Individual

Solo Backend:
```bash
python backend_run.py
```

Solo Frontend:
```bash
python frontend_run.py
```

## 🌐 URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000/api
- **Health Check**: http://localhost:5000/api/health

## 📝 Uso

1. Abre http://localhost:3000 en tu navegador
2. Haz clic en "Seleccionar Imágenes"
3. Elige una o varias imágenes de gatos/perros
4. Presiona "Clasificar Imágenes"
5. ¡Disfruta de los resultados! 🎉

## ❓ Problemas Comunes

### "Puerto ya en uso"
```bash
# Cambia el puerto en config.py o cierra la aplicación que lo usa
```

### "Modelo no encontrado"
```bash
# Verifica que modelo/modelo.weights.h5 existe
```

### "Error al importar tensorflow"
```bash
# Reinstala las dependencias
pip install -r requirements.txt --upgrade
```

## 🛑 Detener la Aplicación

- Presiona `Ctrl + C` en cada terminal
- O cierra las ventanas de terminal

---

**¿Necesitas ayuda?** Revisa el README.md completo

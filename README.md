# 3ra Entrega Python - Django

### Cómo probar el proyecto:
1. Crear entorno virtual e instalar Django: `pip install django`.
2. Ejecutar migraciones: `python manage.py migrate`.
3. Crear superusuario: `python manage.py createsuperuser`.
4. Correr el servidor: `python manage.py runserver`.
5. **Orden de prueba:**
   - Ir a `/admin` para cargar Categorías, Productos y Proveedores.
   - Ir a la URL principal (`/`) para ver la navegación.
   - Probar los enlaces del menú para verificar la herencia de templates y la visualización de modelos.
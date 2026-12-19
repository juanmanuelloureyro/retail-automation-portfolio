# Tienda online · criterio de diagnóstico (ilustrativo)

1. **Reproducir en staging**, nunca en producción: se clona la tienda y se prueba ahí.
2. **Aislar de a una variable por vez**: desactivar un plugin, una opción de caché, un filtro. Anotar qué cambia.
3. **Caché**: excluir carrito, checkout y cuenta; tener presente que hay más de una capa (servidor y CDN) y que purgar una no limpia la otra.
4. **Actualizaciones**: los plugins críticos se actualizan a mano, primero en staging.
5. **Contenido propio** (portada, bloques): todo el CSS bajo una clase propia, para no chocar con los estilos del tema, y sin símbolos que el editor convierta al guardar.

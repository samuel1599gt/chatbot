🚀 ¿Cómo Funciona el Chatbot?

Este chatbot ha sido diseñado para ofrecer respuestas inteligentes en tiempo real a través de una interfaz web moderna y un sistema de procesamiento de lenguaje natural (NLP). Su funcionamiento se divide en varias etapas clave:

🧩 1. Interacción del Usuario

El usuario ingresa una pregunta desde la interfaz web del chatbot. El mensaje es enviado al servidor mediante una solicitud POST en formato JSON usando JavaScript.

⚙️ 2. Procesamiento en el Servidor

El servidor desarrollado en Flask recibe la solicitud, valida los datos y envía el mensaje al motor de búsqueda semántica.

🧠 3. Análisis con Inteligencia Artificial

El sistema utiliza el modelo SentenceTransformer (all-MiniLM-L6-v2) para convertir la pregunta del usuario y las preguntas del archivo faq.json en vectores numéricos (embeddings).
Luego, se calcula la similitud del coseno para determinar qué pregunta guardada es la más parecida en significado a la del usuario.

✅ 4. Selección de la Mejor Respuesta

Si la similitud supera un umbral mínimo de confianza (0.50), el sistema devuelve la respuesta más adecuada.
Si no, el chatbot responde con un mensaje indicando que no se encontró una coincidencia válida.

📝 5. Registro de Actividad

Cada pregunta realizada por el usuario se almacena automáticamente en un archivo de logs, permitiendo llevar control de uso, análisis de comportamiento y futuras mejoras del sistema.

💬 6. Respuesta al Usuario

Finalmente, el servidor envía la respuesta en formato JSON, la cual es mostrada inmediatamente en la interfaz del chatbot sin necesidad de recargar la página.

video: https://drive.google.com/file/d/1UVZdhUafAGq5ZD5l7kA3KmCeuHZBHCMv/view?usp=sharing 
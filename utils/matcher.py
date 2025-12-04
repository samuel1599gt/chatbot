from sentence_transformers import SentenceTransformer, util

# Cargar modelo de embeddings
model = SentenceTransformer('all-MiniLM-L6-v2')

def buscar_respuesta(mensaje, faq_data):
    preguntas = [item["pregunta"] for item in faq_data]
    respuestas = [item["respuesta"] for item in faq_data]

    # Crear embeddings
    emb_mensaje = model.encode(mensaje, convert_to_tensor=True)
    emb_preguntas = model.encode(preguntas, convert_to_tensor=True)

    # Calcular similitud coseno
    similitudes = util.cos_sim(emb_mensaje, emb_preguntas)[0]

    # Buscar la más alta
    index = similitudes.argmax().item()
    puntaje = similitudes[index].item()

    # Umbral (0.50 es razonable)
    if puntaje < 0.50:
        return "Lo siento, no tengo una respuesta para esa pregunta."

    return respuestas[index]



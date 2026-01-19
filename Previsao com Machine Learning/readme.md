# Inteligência Artificial: Score de Crédito

Desenvolvimento de um modelo capaz de prever se um novo cliente é um "Bom", "Médio" ou "Ruim" pagador.

### ⚙️ Detalhes Técnicos:
* **Pré-processamento:** Foi aplicado o `LabelEncoder` da Scikit-Learn para transformar categorias de texto (como profissão e mix de crédito) em números, permitindo que a IA processe os dados.
* **Modelos Comparados:**
    * **Random Forest (Floresta Decisória):** Apresentou a melhor acurácia para este cenário.
    * **KNN (K-Nearest Neighbors).**
* **Predição:** O modelo final é testado com um novo arquivo de clientes (`novos_clientes.csv`) para classificar perfis inéditos.

### 📦 Bibliotecas:
`pandas`, `scikit-learn`
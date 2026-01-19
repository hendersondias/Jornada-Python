# Automação de Tarefas (Cadastro de Produtos)

Este projeto automatiza a tarefa repetitiva de ler uma base de dados e cadastrar informações em um sistema web.

### 💡 Informações Relevantes:
* **Controle de Fluxo:** Foi utilizado o `time.sleep` e `pyautogui.PAUSE` para garantir que o código espere o tempo de carregamento do navegador, evitando erros de execução.
* **Leitura de Dados:** O Pandas é utilizado para processar o arquivo CSV, permitindo que o bot itere sobre cada linha e preencha os campos automaticamente.

### 📦 Bibliotecas:
`pyautogui`, `pandas`, `openpyxl`
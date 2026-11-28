# 🔗 Encurtador de Links — Python & Flask (MVC + Tabela Hash)

Este projeto é a conversão e evolução para **Python (Flask)** de um sistema originalmente desenvolvido em **Java Swing**, proposto na disciplina de **Métodos de Pesquisa e Ordenação**.

O objetivo principal é demonstrar na prática a aplicação de **Tabelas Hash** (*Hash Tables*) para armazenamento e busca de dados em tempo constante O(1), mantendo a arquitetura organizada no padrão **MVC (Model-View-Controller)** e oferecendo uma interface web moderna e funcional.

---

## 🚀 Diferenciais desta Versão

* **Redirecionamento Real:** Diferente da versão desktop em Java (que apenas simulava um endereço `localhost`), esta versão inicia um servidor web local funcional. Ao clicar no link encurtado gerado, o navegador redireciona automaticamente para o endereço original.
* **Interface Web Moderna:** Desenvolvida em HTML5 e CSS3 com tema escuro (*Dark Mode*), alertas de validação, tabela de histórico dinâmico e botão de cópia rápida para a área de transferência.
* **Autoinstalação de Dependências:** O arquivo principal (`app.py`) verifica automaticamente se o framework `Flask` está instalado no ambiente e realiza a instalação caso necessário (incluindo suporte a ambientes gerenciados pelo `uv` / PEP 668).

---

## 📁 Estrutura de Pastas e Arquivos

```text
encurtador_python/
├── app.py
├── README.md
├── model/
│   └── tabela_hash.py
├── controller/
│   └── encurtador.py
├── utilidades/
│   └── validador_url.py
└── templates/
    └── index.html
```

---

## 🧩 Explicação Detalhada por Camada e Arquivo

### 1. `app.py` (Ponto de Entrada e Roteamento)
É o arquivo principal que inicializa a aplicação web e conecta todas as camadas do projeto.
* **Instalação Automática:** Executa um bloco `try/except` no início para garantir que o `Flask` esteja disponível antes de subir o servidor.
* **Instância da Tabela Hash:** Cria o objeto global `meus_links` em memória RAM, que persiste durante toda a execução do programa.
* **Rota `/` (`GET` e `POST`):** Recebe a URL digitada no formulário, aciona a validação e o encurtamento, e envia o histórico atualizado para a tela.
* **Rota `/<hash_codigo>` (`GET`):** Intercepta o acesso ao link encurtado, consulta o código na `TabelaHash` e realiza o redirecionamento (`redirect`) para o site original (ou exibe erro `404` caso o código não exista).
* **Abertura Automática:** Utiliza `threading.Timer` e `webbrowser` para abrir o navegador padrão automaticamente em `http://127.0.0.1:5000`.

---

### 2. `model/tabela_hash.py` (Camada Model)
Responsável pela estrutura de dados que armazena os links em memória.
* **Classe `TabelaHash`:** Encapsula um dicionário nativo do Python (`self.links = {}`), que internamente implementa uma tabela de dispersão (*Hash Table*).
* **Mapeamento Chave → Valor:**
  * **Chave (`str`):** O código hash curto gerado a partir da URL.
  * **Valor (`str`):** O endereço web original completo e normalizado.

---

### 3. `controller/encurtador.py` (Camada Controller)
Contém a regra de negócio para gerar os códigos curtos e recuperar os links originais.
* **`encurtar(link_original, tabela, host_base)`:** Normaliza a URL recebida, gera um resumo criptográfico **SHA-256** (reduzido aos 7 primeiros caracteres hexadecimais para evitar colisões), armazena o par na `TabelaHash` e retorna o link curto completo.
* **`buscar_por_hash(hash_codigo, tabela)`:** Realiza a busca direta O(1) pela chave na tabela hash e retorna a URL original correspondente.

---

### 4. `utilidades/validador_url.py` (Camada Utilidades)
Classe auxiliar dedicada à higienização e validação das entradas do usuário.
* **`normalizar_url(url_str)`:** Remove espaços extras e adiciona automaticamente o prefixo `https://` caso o usuário tenha digitado apenas o domínio (ex: `google.com`).
* **`is_link_valido(url_str)`:** Utiliza a biblioteca nativa `urllib.parse` para verificar se a URL possui uma estrutura válida, garantindo a presença de um domínio (`netloc`) com ponto e sem caracteres malformados.

---

### 5. `templates/index.html` (Camada View)
Interface gráfica da aplicação renderizada pelo motor de templates **Jinja2** do Flask.
* **Formulário de Entrada:** Campo de texto para inserção do link original e botões de ação (*Gerar link* e *Limpar*).
* **Exibição de Feedback:** Mostra mensagens de erro caso a URL seja inválida ou destaca o link curto gerado com opção de clique direto.
* **Tabela de Histórico:** Lista todos os links encurtados na sessão atual (ordenados do mais recente para o mais antigo), exibindo o **Hash (Chave)**, o **Link Encurtado**, o **Link Original** e um botão **Copiar** com feedback visual em JavaScript.

---

## ▶️ Como Executar o Projeto

1. Certifique-se de ter o **Python 3** instalado no computador.
2. Abra o terminal na pasta `encurtador_python` e execute:
   ```bash
   python app.py
   ```
3. Aguarde a inicialização do servidor; o navegador abrirá automaticamente no endereço:
   ```text
   http://127.0.0.1:5000
   ```

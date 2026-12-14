# Simulação Educacional de Ransomware e Keylogger com Python

> **Aviso Legal e Ético:** Este projeto foi desenvolvido exclusivamente para fins **educacionais e de pesquisa em segurança da informação**, como parte de um desafio prático da DIO. Todos os testes devem ser executados **apenas em ambientes isolados e controlados** (máquinas virtuais ou diretórios de teste dedicados). Não utilize este código em sistemas de terceiros ou sem autorização expressa.

## 📌 Sobre o Desafio

Este repositório reúne a implementação e a documentação de simulações práticas em **Python** abordando o comportamento de **Ransomware** e **Keylogger**, além de uma análise sobre prevenção, detecção e defesa contra essas ameaças.

### Objetivos de Aprendizagem

* Compreender o funcionamento prático de rotinas de criptografia/resgate (Ransomware) e captura de entrada (Keylogger).
* Identificar vetores de ataque, falhas de configuração e comportamentos humanos explorados nesses cenários.
* Estruturar scripts em Python em ambiente controlado para fins de estudo.
* Analisar contramedidas defensivas e registrar o processo como portfólio técnico no GitHub.

---

## 🛠️ Ambiente e Tecnologias

* **Linguagem:** Python 3.x
* **Ambiente de Teste:** Máquina virtual / diretório isolado (`100%` controlado)
* **Principais Bibliotecas / Recursos:** *(preencha com as libs usadas, ex.: `cryptography`, `pynput`, `smtplib`, `os`)*

---

## 📂 Estrutura do Repositório

```text
.
├── README.md
├── ransomware/
│   ├── encrypt.py          # Script de criptografia dos arquivos de teste
│   ├── decrypt.py          # Script de restauração/descriptografia
│   ├── LEIA_ISSO.txt       # Nota/mensagem simulada de "resgate" gerada após a execução
│   └── test_files/         # Diretório isolado com arquivos fictícios para o laboratório
│       ├── dados.txt       # Arquivo de texto fictício usado como alvo de teste
│       └── senhas.txt      # Arquivo fictício simulando credenciais sensíveis
└── keylogger/
    └── keylogger.py        # Script de captura de teclas e envio de log
```

---

## 🔐 1. Ransomware Simulado

### Como funciona na simulação

1. **Preparação:** Foram criados os arquivos fictícios `dados.txt` e `senhas.txt` dentro do diretório isolado `ransomware/test_files/` para evitar qualquer risco a dados reais.
2. **Criptografia e Descriptografia:** O script `encrypt.py` percorre os arquivos alvo e aplica a rotina criptográfica definida no laboratório, enquanto o `decrypt.py` realiza a restauração para validar a reversibilidade do processo.
3. **Mensagem de Resgate:** Ao final da execução, o arquivo `LEIA_ISSO.txt` apresenta o aviso simulado informando o status dos arquivos de teste.

---

## ⌨️ 2. Keylogger Simulado

### Como funciona na simulação

1. **Captura em `.txt`:** O script `keylogger.py` registra as teclas pressionadas durante o teste em um arquivo de log local (`.txt`).
2. **Comportamento Furtivo:** Foram avaliados aspectos de discrição na execução e armazenamento dentro do ambiente de laboratório.
3. **Envio por E-mail:** Configuração de rotina automatizada de envio do relatório para uma caixa de e-mail de testes controlada.

---

## 🛡️ Reflexão sobre Defesa e Mitigação

Simular o ataque ajuda principalmente a entender **como defender**:

* **Antivírus / EDR:** Monitoram acesso massivo a arquivos, alterações de extensão, injeção de processos, hooks de teclado e conexões de saída suspeitas.
* **Firewall e Controle de Rede:** Restringem exfiltração de dados (como envios SMTP/HTTP não autorizados) e bloqueiam comunicações com destinos desconhecidos.
* **Sandboxing e Isolamento:** Executam anexos ou binários suspeitos em ambiente contido antes de tocarem o sistema principal.
* **Backups e Privilégio Mínimo:** Backups offline/versionados reduzem o impacto de ransomware, enquanto contas sem privilégios administrativos limitam persistência e alterações no sistema.
* **Conscientização do Usuário:** Treinamento contra phishing, anexos maliciosos e downloads de fontes não confiáveis continua sendo uma barreira essencial.

---

## 💡 Conclusão e Aprendizados

*(Escreva aqui 1 ou 2 parágrafos curtos com o que mais chamou sua atenção durante os testes e como esse exercício se conecta aos seus estudos de segurança.)*

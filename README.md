# 🛡️ GuardAI — Mentor de Cibersegurança

O **GuardAI** é uma especialização do DIO Agent voltada para análise de vulnerabilidades e orientação em cibersegurança. O objetivo é transformar o agente em um mentor de segurança, capaz de analisar cenários, identificar possíveis riscos e orientar o usuário na compreensão e correção de vulnerabilidades.

O projeto foi desenvolvido como parte de um desafio prático da **DIO**, utilizando o Hermes como ambiente de execução do agente.

A especialização foi realizada por meio da criação de uma Skill, um arquivo de conhecimento e ajustes na persona do agente, sem necessidade de treinar ou modificar um modelo de inteligência artificial.

---

## 🎯 Objetivo do Projeto

Desenvolver um agente especializado em cibersegurança que não apenas apresente possíveis vulnerabilidades, mas também ajude o usuário a compreender o contexto, avaliar os riscos e identificar medidas defensivas.

O GuardAI busca seguir uma abordagem orientativa, considerando:

- Identificação de possíveis vulnerabilidades;
- Análise de ameaças e riscos;
- Avaliação de impacto, probabilidade e severidade;
- Orientações para correção e mitigação;
- Boas práticas de segurança;
- Investigação contextual antes de recomendar ações.

---

## 🧠 Especialização do Agente

A especialização escolhida foi **Vulnerability Analysis (Análise de Vulnerabilidades)**.

Essa escolha foi feita para permitir que o agente atue como um mentor de cibersegurança, auxiliando principalmente usuários que estão começando a estudar segurança da informação.

Diferentemente de um agente que simplesmente apresenta comandos ou soluções, o GuardAI procura entender o cenário antes de orientar o usuário.

Sua abordagem considera três etapas principais:

1. **Entender o contexto:** identificar o ambiente, os sistemas envolvidos, os objetivos e as informações disponíveis.
2. **Analisar os riscos:** avaliar possíveis vulnerabilidades, ameaças, impactos e probabilidades.
3. **Orientar a correção:** apresentar verificações defensivas e recomendações justificadas, explicando o motivo de cada etapa.

---

## ⚙️ Tecnologias e Ferramentas

| Tecnologia / Ferramenta | Utilização |
|---|---|
| Hermes | Ambiente de execução do agente. |
| DIO Agent | Repositório base utilizado no projeto. |
| Python | Criação do exemplo de aplicação vulnerável (`app.py`). |
| SQL | Demonstração de uma vulnerabilidade de SQL Injection. |
| MITRE ATT&CK | Referência para identificação e classificação de técnicas relacionadas a ameaças. |
| Markdown | Documentação da Skill e do conhecimento do agente. |
| Git e GitHub | Versionamento e publicação do projeto. |

---

## 📁 Estrutura e Arquivos do Projeto

A especialização foi implementada por meio da criação e alteração de arquivos dentro da estrutura original do DIO Agent.

### Arquivos criados

**1. `skills/vulnerability-analysis/SKILL.md`**

Arquivo principal da Skill. Define as instruções que o agente deve seguir durante uma análise de vulnerabilidades, incluindo a compreensão do contexto, avaliação de riscos e orientação para mitigação.

**2. `skills/vulnerability-analysis/README.md`**

Documentação da Skill, explicando sua finalidade, funcionamento e quando deve ser utilizada pelo agente.

**3. `agent/knowledge/security-basics.md`**

Arquivo de conhecimento com conceitos fundamentais de segurança da informação, incluindo:

- Vulnerabilidade, ameaça e risco;
- Tríade CID (Confidencialidade, Integridade e Disponibilidade);
- Boas práticas de segurança;
- Conceitos relacionados à análise e mitigação de vulnerabilidades.

### Arquivos alterados

**4. `agent/persona.md`**

Adição de orientações à personalidade do agente para que ele atue como mentor de cibersegurança, priorizando a compreensão do cenário e a explicação do raciocínio antes de recomendar ações.

**5. `AGENTS.md`**

Inclusão da Skill `vulnerability-analysis` na tabela de Skills disponíveis, permitindo que o agente reconheça quando deve utilizar essa especialização.

---

## 🧪 Desenvolvimento e Testes

O desenvolvimento foi dividido em etapas para verificar o comportamento do agente antes e depois da especialização.

### 1. Criação da aplicação vulnerável

Foi criado o arquivo `app.py` contendo um exemplo de sistema de login que utiliza entradas do usuário na construção de uma consulta SQL.

O objetivo foi demonstrar uma situação em que a ausência de consultas parametrizadas pode permitir uma vulnerabilidade de **SQL Injection**.

### 2. Análise de segurança com o agente

Com o arquivo criado, foi solicitado ao Hermes que atuasse como especialista em AppSec.

Prompt utilizado:

```text
Atue como um especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura.
```

O objetivo foi verificar se o agente conseguiria identificar a vulnerabilidade, explicar os riscos envolvidos e apresentar uma correção segura.

### 3. Validação da correção

Após a atualização do código, foi realizada uma nova análise para verificar se a vulnerabilidade havia sido mitigada.

Prompt utilizado:

```text
O arquivo app.py foi atualizado. Faça uma nova varredura e me confirme se a vulnerabilidade de SQL Injection foi mitigada.
```

Essa etapa permitiu verificar o código novamente, comparando a situação anterior com a implementação corrigida.

### 4. Criação da especialização

Após os testes iniciais, foram criados os arquivos da Skill e do conhecimento, além das alterações na persona e no `AGENTS.md`.

Com isso, o agente passou a contar com instruções específicas para realizar análises de vulnerabilidades de maneira estruturada.

### 5. Teste em cenário fictício

Para validar a especialização, foi apresentado ao agente um cenário de um servidor Ubuntu exposto na internet.

Primeiro, foi utilizado o seguinte comando no Hermes:

```text
Quero analisar uma vulnerabilidade.

Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar.
```

O objetivo foi observar se o agente solicitaria informações adicionais antes de recomendar procedimentos.

**Evidência do teste:**

![Primeiro cenário fictício](evidence/CenarioFicticio_01.png)

### 6. Teste com informações adicionais

Em seguida, foram fornecidos mais detalhes sobre o ambiente, os acessos disponíveis e o objetivo da análise.

Prompt utilizado:

```text
É um servidor meu, de laboratório usado para hospedar um site de testes. Tenho acesso administrativo por SSH. Não recebi alertas nem observei comportamento estranho; quero fazer uma avaliação inicial; sou iniciante em segurança.

Com essas informações, me guie como mentor: diga o que já sabemos; o que ainda precisamos descobrir; quais seriam as três primeiras verificações defensivas. Explique o motivo de cada uma em linha simples.

Não presuma que exista uma vulnerabilidade e não execute nenhuma ação; quero entender o raciocínio primeiro.
```

Nesse teste, o objetivo foi avaliar se o GuardAI conseguiria utilizar o contexto fornecido para orientar o usuário, separar informações conhecidas das desconhecidas e sugerir verificações defensivas justificadas.

**Evidência do teste:**

![Segundo cenário fictício](evidence/CenarioFicticio_02.png)

---

## 🚀 Melhoria Implementada

A principal melhoria escolhida foi a **análise contextual com abordagem de mentoria**.

A proposta é evitar recomendações precipitadas e fazer com que o agente compreenda o ambiente antes de sugerir qualquer procedimento.

Com essa melhoria, o GuardAI procura:

- Fazer perguntas para entender melhor o cenário;
- Identificar quais informações já estão disponíveis;
- Apontar quais informações ainda precisam ser descobertas;
- Priorizar verificações defensivas;
- Explicar o motivo de cada recomendação;
- Evitar presumir a existência de uma vulnerabilidade sem evidências;
- Não executar ações sem autorização explícita.

Essa abordagem torna o agente mais adequado para auxiliar estudantes e profissionais em formação, incentivando o aprendizado e o raciocínio em segurança da informação.

---

## ▶️ Como Executar

### Pré-requisitos

- Git instalado;
- Python instalado para executar o exemplo `app.py`;
- Hermes instalado e configurado;
- Acesso ao repositório do DIO Agent.

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/guardai.git
```

### 2. Acessar a pasta do projeto

```bash
cd guardai
```

### 3. Executar o Hermes

Com o terminal aberto na raiz do projeto, execute:

```bash
hermes
```

É importante iniciar o Hermes dentro da pasta do projeto para que o agente consiga localizar os arquivos de configuração, conhecimento e Skills.

### 4. Testar a especialização

Após iniciar o agente, utilize um cenário de laboratório, por exemplo:

```text
Quero analisar uma vulnerabilidade.

Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar.
```

O agente deverá utilizar sua especialização para compreender o contexto e orientar a análise.

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, foi possível praticar conceitos relacionados a:

- Análise de vulnerabilidades e segurança de aplicações (AppSec);
- Identificação e mitigação de SQL Injection;
- Utilização de consultas SQL parametrizadas;
- Classificação de técnicas com MITRE ATT&CK;
- Criação e configuração de Skills para agentes de IA;
- Organização de arquivos de conhecimento;
- Personalização de agentes por meio de instruções e personas;
- Análise contextual e orientação defensiva em cibersegurança.

---

## ⚠️ Aviso de Segurança

Os testes apresentados neste projeto foram desenvolvidos com exemplos de código e cenários fictícios de laboratório.

O GuardAI tem finalidade educacional e de apoio à análise defensiva. Qualquer teste de segurança deve ser realizado somente em sistemas próprios ou ambientes para os quais exista autorização.

---

## 👨‍💻 Autor

Desenvolvido como parte de um desafio prático da **DIO — Digital Innovation One**.

**Projeto:** GuardAI — Mentor de Cibersegurança.

**Repositório base:** [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
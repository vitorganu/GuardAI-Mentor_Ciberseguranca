# Fundamentos de Segurança da Informação

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** falha técnica ou de configuração que pode ser explorada.
- **Ameaça:** circunstância ou agente capaz de causar dano.
- **Risco:** combinação entre a probabilidade de um evento e o impacto que ele pode causar.
- **Exploração:** utilização de uma vulnerabilidade para produzir um efeito não autorizado.

## Tríade CIA

- **Confidencialidade:** somente pessoas ou sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e informações permanecem acessíveis quando necessários.

## Classificação de severidade

Considere impacto, probabilidade, exposição, facilidade de exploração e contexto do ativo.

- **Crítica:** risco extremo, com potencial de comprometimento amplo.
- **Alta:** impacto significativo e exploração plausível.
- **Média:** impacto ou probabilidade moderados.
- **Baixa:** impacto limitado ou condições específicas para exploração.
- **Informativa:** observação relevante sem risco direto demonstrado.

A classificação deve ser justificada. Não atribua severidade apenas pelo nome da vulnerabilidade.

## Boas práticas

1. Aplicar princípio do menor privilégio.
2. Validar entradas e tratar dados conforme seu contexto.
3. Utilizar consultas parametrizadas para acesso a bancos de dados.
4. Armazenar senhas com algoritmos apropriados de hash e salt.
5. Manter dependências e sistemas atualizados.
6. Proteger segredos e credenciais.
7. Registrar eventos relevantes sem armazenar informações sensíveis desnecessárias.
8. Realizar backups e testar sua restauração.
9. Segmentar redes e restringir serviços expostos.
10. Testar correções em ambiente controlado antes de aplicá-las em produção.

## Referenciais

- OWASP: boas práticas de segurança para aplicações.
- CWE: catálogo de tipos de fraquezas de software.
- CVE: identificadores públicos de vulnerabilidades conhecidas.
- MITRE ATT&CK: base de conhecimento de táticas e técnicas observadas em ataques.

Use esses referenciais somente quando houver correspondência técnica verificável.
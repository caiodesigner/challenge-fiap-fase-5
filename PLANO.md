# Plano de implementação — Guardiã AI

## Escopo

Construir uma aplicação de apoio ao atendimento que aborde saúde e segurança da mulher em uma única jornada. O cenário principal é o atendimento de gestantes hospitalizadas com síndrome respiratória aguda grave (SRAG), com análise experimental dos dados e possibilidade de registrar relato sobre segurança. O profissional mantém a decisão final. A utilidade clínica de um modelo depende de validação e da confirmação da disponibilidade temporal das variáveis.

A solução não fará diagnóstico definitivo, não prescreverá medicamentos e não tomará decisões de segurança automaticamente. A escolha final do conjunto de dados e dos documentos dependerá da disponibilidade e adequação ao cenário.

## Etapas

1. **Definir dados e fontes — concluída.** Fontes e limitações estão em [FONTES.md](FONTES.md). O treinamento, a LLM e a recuperação de documentos deverão rodar localmente.
2. **Explorar e preparar os dados — recorte experimental preparado.** Resultados e pendências de validação em [PREPARACAO-DADOS.md](PREPARACAO-DADOS.md). Não se demonstrou a disponibilidade dos sintomas no início da internação.
3. **Treinar e avaliar modelos — comparação experimental concluída.** Dois modelos foram comparados e um foi selecionado para demonstração experimental. As métricas, erros e restrições estão em [RESULTADOS-MODELOS.md](RESULTADOS-MODELOS.md); os resultados não autorizam uso assistencial.
4. **Explicar as predições — concluída para o modelo experimental.** A decomposição individual e suas limitações estão em [EXPLICABILIDADE.md](EXPLICABILIDADE.md).
5. **Integrar LLM e RAG — implementação experimental; validação pendente.** O fluxo local e suas limitações estão em [RAG-LOCAL.md](RAG-LOCAL.md). É necessário validar qualidade e aderência das respostas antes da demonstração.
6. **Organizar e disponibilizar a jornada.** Usar LangChain ou LangGraph para coordenar a entrada de dados, execução do modelo, consulta aos documentos e geração da explicação. Criar uma forma simples de execução, como interface web ou API, que apresente os resultados ao profissional e deixe claro o papel de apoio da IA.
7. **Registrar as análises.** Implementar registro que permita identificar quais informações foram usadas e qual resultado foi produzido em cada análise, respeitando o uso preferencial de dados públicos, anonimizados ou sintéticos.
8. **Validar a jornada e os limites.** Verificar o fluxo completo, a consulta à base, a explicação da predição, os registros e o comportamento da LLM diante de informações insuficientes. Conferir que a aplicação preserva a decisão humana e não oferece diagnóstico definitivo, prescrição ou decisão automática de segurança.
9. **Preparar a entrega.** Disponibilizar no repositório código-fonte, notebooks ou scripts de treinamento, instruções de execução e README com problema, arquitetura e principais resultados. Criar um Dockerfile para execução containerizada. Produzir relatório técnico em PDF com problema, dados, preparação, modelos, métricas, integração com LLM, RAG e limitações. Gravar vídeo de até 15 minutos, público ou não listado no YouTube ou Vimeo, demonstrando a jornada completa da entrada ao resultado.

## Critério de conclusão

O projeto estará pronto para entrega quando a jornada funcionar de ponta a ponta, todos os itens obrigatórios acima estiverem documentados e os artefatos exigidos estiverem disponíveis. Áudio, imagem, vídeo como entrada e arquitetura com múltiplos agentes não integram este escopo.

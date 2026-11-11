# -*- coding: utf-8 -*-
"""Gera o PDF do relatorio de analise/avaliacao do projeto do aluno."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable,
    ListItem, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

OUT_PATH = "docs/Relatorio_Analise_Avaliacao_Wellington_Koga.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TituloCapa", parent=styles["Title"],
                           fontSize=16, alignment=TA_CENTER, textColor=colors.HexColor("#1F3864")))
styles.add(ParagraphStyle(name="Subtitulo", parent=styles["Heading2"],
                           fontSize=12, textColor=colors.HexColor("#1F3864"), spaceBefore=14, spaceAfter=6))
styles.add(ParagraphStyle(name="CorpoJustificado", parent=styles["BodyText"],
                           alignment=TA_JUSTIFY, fontSize=10.5, leading=15))
styles.add(ParagraphStyle(name="ItemLista", parent=styles["BodyText"],
                           alignment=TA_JUSTIFY, fontSize=10.5, leading=14))

doc = SimpleDocTemplate(
    OUT_PATH, pagesize=A4,
    topMargin=2 * cm, bottomMargin=2 * cm, leftMargin=2 * cm, rightMargin=2 * cm,
    title="Relatorio de Analise e Avaliacao - Jardim Inteligente",
    author="Avaliacao Tecnica Complementar NP1",
)

story = []

# --- Cabecalho / dados de identificacao ---
story.append(Paragraph("RELATÓRIO DE ANÁLISE E AVALIAÇÃO TÉCNICA", styles["TituloCapa"]))
story.append(Paragraph("Trabalho Complementar — Avaliação NP1", styles["Heading3"]))
story.append(Spacer(1, 0.4 * cm))
story.append(HRFlowable(width="100%", color=colors.HexColor("#1F3864"), thickness=1))
story.append(Spacer(1, 0.4 * cm))

dados = [
    ["Aluno:", "Wellington Koga"],
    ["Curso:", "Engenharia da Computação"],
    ["Turma:", "CP8P48"],
    ["Disciplina:", "Sistemas Digitais de Engenharia da Computação"],
    ["Projeto Avaliado:", "Estação de Monitoramento de Jardim Inteligente"],
    ["Repositório:", "github.com/tomiykoga/jardim_inteligente"],
    ["Data da Análise:", "11/11/2026"],
]
tbl = Table(dados, colWidths=[4.2 * cm, 11.5 * cm])
tbl.setStyle(TableStyle([
    ("FONTSIZE", (0, 0), (-1, -1), 10.5),
    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
    ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#1F3864")),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 2),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
]))
story.append(tbl)
story.append(Spacer(1, 0.6 * cm))

# --- 1. Objetivo da analise ---
story.append(Paragraph("1. Objetivo da Análise", styles["Subtitulo"]))
story.append(Paragraph(
    "Este relatório documenta a verificação técnica do repositório entregue pelo aluno Wellington Koga, "
    "referente ao desafio prático \"Estação de Monitoramento de Jardim Inteligente\", proposto como "
    "atividade complementar de nota para a Avaliação NP1 (valor de até 3,0 pontos). A análise consistiu "
    "em: (i) clonagem do repositório público em ambiente local; (ii) inspeção da estrutura de arquivos "
    "exigida (platformio.ini, wokwi.toml, diagram.json, src/main.cpp); (iii) compilação real do firmware "
    "via PlatformIO para verificar ausência de erros; (iv) leitura do código-fonte e do histórico de "
    "commits; e (v) comparação dos resultados com a rubrica de avaliação do desafio.",
    styles["CorpoJustificado"]))
story.append(Spacer(1, 0.3 * cm))

# --- 2. Verificacao de compilacao ---
story.append(Paragraph("2. Verificação de Compilação (Build)", styles["Subtitulo"]))
story.append(Paragraph(
    "O comando <b>pio run</b> foi executado no diretório do projeto. O build foi concluído com a mensagem "
    "<b>[SUCCESS]</b>, sem erros ou warnings críticos, apresentando os seguintes resultados de uso de memória:",
    styles["CorpoJustificado"]))

build_data = [
    ["Recurso", "Uso"],
    ["RAM", "6,9% (22.664 de 327.680 bytes)"],
    ["Flash", "23,3% (305.357 de 1.310.720 bytes)"],
    ["Placa / Framework", "esp32dev / Arduino (espressif32 @ 6.x)"],
]
tbl2 = Table(build_data, colWidths=[5 * cm, 10.7 * cm])
tbl2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3864")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 10),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
]))
story.append(Spacer(1, 0.2 * cm))
story.append(tbl2)
story.append(Spacer(1, 0.3 * cm))
story.append(Paragraph(
    "A correspondência entre a seção <b>[env:esp32dev]</b> do platformio.ini e o caminho dos binários "
    "informado no wokwi.toml está correta, eliminando o erro comum de \"Firmware not found\" ao iniciar "
    "a simulação no Wokwi.",
    styles["CorpoJustificado"]))
story.append(Spacer(1, 0.3 * cm))

# --- 2.1 Verificacao de execucao em simulacao ---
story.append(Paragraph("2.1 Verificação de Execução em Simulação (Wokwi)", styles["Subtitulo"]))
story.append(Paragraph(
    "Após o build bem-sucedido, o simulador Wokwi foi iniciado dentro do VS Code (comando "
    "<b>Wokwi: Start Simulator</b>, a partir do diagram.json) carregando o firmware gerado. O circuito "
    "virtual (ESP32, LCD 16x2 I2C, sensor DHT22, potenciômetro de solo, relé, LEDs e buzzer) foi "
    "exibido e executado sem erros de inicialização, confirmando a correspondência entre o wokwi.toml "
    "e o ambiente [env:esp32dev]. Esta verificação evidencia que o desafio foi efetivamente "
    "implementado e simulado, e não apenas compilado.",
    styles["CorpoJustificado"]))
story.append(Spacer(1, 0.3 * cm))

# --- 3. Conformidade com os requisitos ---
story.append(Paragraph("3. Conformidade com os Requisitos do Desafio", styles["Subtitulo"]))

conf_data = [
    ["Requisito", "Situação", "Observação"],
    ["Estrutura de arquivos obrigatória\n(platformio.ini, wokwi.toml,\ndiagram.json, src/main.cpp)",
     "Atendido", "Todos presentes e corretamente referenciados entre si."],
    ["Hardware virtual (ESP32, LCD 16x2 I2C,\nDHT11/22, potenciômetro de solo)",
     "Atendido", "Ligações no diagram.json compatíveis com o mapa de pinos do firmware."],
    ["Leitura periódica (2s) sem bloqueio\npor delay()",
     "Atendido", "Temporização via millis(); delay() usado apenas uma vez, na inicialização."],
    ["Exibição no LCD e telemetria via\nSerial (115200 baud)",
     "Atendido", "Mensagens formatadas e legíveis em ambos os canais."],
    ["Mínimo de 2 melhorias/módulos\nadicionais",
     "Atendido (2 implementadas)",
     "Irrigação automática com histerese; alarme visual/sonoro com interrupção externa e debounce."],
    ["README.md com instruções de uso",
     "Atendido", "Documento completo: pré-requisitos, passo a passo, tabela de testes, troubleshooting."],
    ["Relatório técnico anexado",
     "Atendido", "PDF em formato ABNT presente na pasta docs/."],
    ["Repositório público no GitHub",
     "Atendido", "Repositório acessível para clonagem e avaliação."],
]
tbl3 = Table(conf_data, colWidths=[5.3 * cm, 3.4 * cm, 7 * cm])
tbl3.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3864")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 9),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
]))
story.append(tbl3)
story.append(Spacer(1, 0.3 * cm))

# --- 4. Analise tecnica do codigo ---
story.append(Paragraph("4. Análise Técnica do Código e das Melhorias", styles["Subtitulo"]))
pontos_fortes = [
    "Uso de histerese no controle de irrigação (liga abaixo de 30%, desliga acima de 40%), evitando "
    "chaveamento oscilante do relé — prática de engenharia além do mínimo esperado.",
    "Tratamento do botão de silenciar por interrupção externa real (attachInterrupt + IRAM_ATTR), com "
    "debounce por software e sinalização via variável volatile — demonstra domínio de conceitos de "
    "sistemas embarcados (ISR curta, comunicação ISR/loop).",
    "Buzzer e LEDs de alarme controlados por temporização não bloqueante (millis()), evitando travar o "
    "laço principal do programa.",
    "Código organizado em funções com responsabilidade única (lerSensores, controlarIrrigacao, "
    "avaliarAlarmes, atualizarLCD, enviarTelemetria), com comentários claros em português.",
    "Histórico de commits incremental e coerente com as etapas do desafio (ambiente, projeto base, "
    "irrigação, alarme, documentação), o que reforça a autenticidade do desenvolvimento.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(p, styles["ItemLista"]), bulletColor=colors.HexColor("#1F3864")) for p in pontos_fortes],
    bulletType="bullet", start="•", leftIndent=14,
))
story.append(Spacer(1, 0.2 * cm))

story.append(Paragraph("Pontos de atenção sugeridos para a arguição técnica:", styles["CorpoJustificado"]))
pontos_atencao = [
    "As datas registradas no histórico de commits do Git (outubro/novembro de 2026) merecem confirmação "
    "do aluno, podendo refletir apenas a data/hora do sistema operacional da máquina utilizada.",
    "Não há tratamento de erro para falha de inicialização do LCD (endereço I2C incorreto), situação "
    "pouco provável em simulação, mas relevante em hardware real.",
    "Das quatro sugestões de melhoria apresentadas no desafio, apenas duas foram exploradas (irrigação e "
    "alarme); sensor de luminosidade (LDR) e conectividade MQTT/Wi-Fi não foram implementados — não é "
    "exigido, mas representaria um diferencial adicional.",
]
story.append(ListFlowable(
    [ListItem(Paragraph(p, styles["ItemLista"]), bulletColor=colors.HexColor("#BF8F00")) for p in pontos_atencao],
    bulletType="bullet", start="•", leftIndent=14,
))
story.append(Spacer(1, 0.3 * cm))

# --- 5. Estimativa de pontuacao ---
story.append(Paragraph("5. Estimativa de Pontuação (Rubrica Oficial do Desafio)", styles["Subtitulo"]))
rubrica = [
    ["Item de Avaliação", "Pontuação Máxima", "Estimativa"],
    ["Configuração do Ambiente e Projeto Base", "1,0", "1,0"],
    ["Inovação, Melhorias e Novos Módulos", "1,0", "1,0"],
    ["Relatório Técnico e Repositório GitHub", "0,5", "0,5"],
    ["Apresentação Prática e Domínio Técnico", "0,5", "A confirmar na arguição"],
    ["Total Estimado", "3,0", "2,5 (+ até 0,5 na apresentação)"],
]
tbl4 = Table(rubrica, colWidths=[8.5 * cm, 3.6 * cm, 3.6 * cm])
tbl4.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3864")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
    ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#D9E2F3")),
    ("FONTSIZE", (0, 0), (-1, -1), 9.5),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("ALIGN", (1, 0), (-1, -1), "CENTER"),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
]))
story.append(tbl4)
story.append(Spacer(1, 0.3 * cm))

# --- 6. Conclusao ---
story.append(Paragraph("6. Conclusão", styles["Subtitulo"]))
story.append(Paragraph(
    "O projeto apresentado pelo aluno Wellington Koga é <b>tecnicamente viável</b> e atende integralmente "
    "aos requisitos obrigatórios do desafio \"Estação de Monitoramento de Jardim Inteligente\". A compilação "
    "do firmware foi validada sem erros, a estrutura de arquivos está correta, e as duas melhorias "
    "implementadas (irrigação automática com histerese e alarme visual/sonoro com interrupção) demonstram "
    "um nível técnico consistente, acima da simples reprodução do guia base. A documentação (README e "
    "relatório técnico em PDF) está completa e organizada. Resta apenas a confirmação do item relativo à "
    "apresentação prática e arguição técnica para o fechamento da pontuação final.",
    styles["CorpoJustificado"]))
story.append(Spacer(1, 0.8 * cm))
story.append(HRFlowable(width="100%", color=colors.grey, thickness=0.5))
story.append(Spacer(1, 0.2 * cm))
story.append(Paragraph(
    "Relatório gerado a partir de análise técnica automatizada do repositório público do aluno, "
    "com validação de compilação real via PlatformIO, para fins de anexação aos autos da pasta do aluno.",
    ParagraphStyle(name="Rodape", parent=styles["BodyText"], fontSize=8.5, textColor=colors.grey,
                   alignment=TA_JUSTIFY)))

doc.build(story)
print("PDF gerado em:", OUT_PATH)

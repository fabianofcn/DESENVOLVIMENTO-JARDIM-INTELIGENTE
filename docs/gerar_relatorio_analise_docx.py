# -*- coding: utf-8 -*-
"""Gera o DOCX do relatorio de analise/avaliacao do projeto do aluno."""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT_PATH = "docs/Relatorio_Analise_Avaliacao_Wellington_Koga.docx"
AZUL = RGBColor(0x1F, 0x38, 0x64)

doc = Document()

# Margens da pagina
section = doc.sections[0]
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)
section.left_margin = Cm(2)
section.right_margin = Cm(2)

# Fonte padrao do documento
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10.5)


def set_cell_shading(cell, color_hex):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color_hex)
    cell._tc.get_or_add_tcPr().append(shd)


def add_table(headers, rows, col_widths_cm):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.size = Pt(9.5)
        set_cell_shading(hdr_cells[i], "1F3864")

    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            run = p.add_run(val)
            run.font.size = Pt(9.5)

    for i, w in enumerate(col_widths_cm):
        for row in table.rows:
            row.cells[i].width = Cm(w)

    doc.add_paragraph()
    return table


def add_heading(text):
    h = doc.add_heading(level=2)
    run = h.add_run(text)
    run.font.color.rgb = AZUL
    run.font.size = Pt(13)
    return h


def add_body(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.add_run(text)
    return p


def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
    p.add_run(text)
    return p


# --- Capa / titulo ---
titulo = doc.add_paragraph()
titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = titulo.add_run("RELATÓRIO DE ANÁLISE E AVALIAÇÃO TÉCNICA")
run.bold = True
run.font.size = Pt(18)
run.font.color.rgb = AZUL

subtitulo = doc.add_paragraph()
subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = subtitulo.add_run("Trabalho Complementar — Avaliação NP1")
run2.italic = True
run2.font.size = Pt(12)

doc.add_paragraph()

# --- Dados de identificacao ---
dados = [
    ("Aluno:", "Wellington Koga"),
    ("Curso:", "Engenharia da Computação"),
    ("Turma:", "CP8P48"),
    ("Disciplina:", "Sistemas Digitais de Engenharia da Computação"),
    ("Projeto Avaliado:", "Estação de Monitoramento de Jardim Inteligente"),
    ("Repositório:", "github.com/tomiykoga/jardim_inteligente"),
    ("Data da Análise:", "11/11/2026"),
]
tabela_id = doc.add_table(rows=0, cols=2)
tabela_id.alignment = WD_TABLE_ALIGNMENT.LEFT
for label, valor in dados:
    row = tabela_id.add_row().cells
    row[0].width = Cm(4.2)
    row[1].width = Cm(11.5)
    p0 = row[0].paragraphs[0]
    r0 = p0.add_run(label)
    r0.bold = True
    r0.font.color.rgb = AZUL
    row[1].paragraphs[0].add_run(valor)
doc.add_paragraph()

# --- 1. Objetivo ---
add_heading("1. Objetivo da Análise")
add_body(
    "Este relatório documenta a verificação técnica do repositório entregue pelo aluno Wellington Koga, "
    "referente ao desafio prático \"Estação de Monitoramento de Jardim Inteligente\", proposto como "
    "atividade complementar de nota para a Avaliação NP1 (valor de até 3,0 pontos). A análise consistiu "
    "em: (i) clonagem do repositório público em ambiente local; (ii) inspeção da estrutura de arquivos "
    "exigida (platformio.ini, wokwi.toml, diagram.json, src/main.cpp); (iii) compilação real do firmware "
    "via PlatformIO para verificar ausência de erros; (iv) leitura do código-fonte e do histórico de "
    "commits; e (v) comparação dos resultados com a rubrica de avaliação do desafio."
)

# --- 2. Build ---
add_heading("2. Verificação de Compilação (Build)")
add_body(
    "O comando pio run foi executado no diretório do projeto. O build foi concluído com a mensagem "
    "[SUCCESS], sem erros ou warnings críticos, apresentando os seguintes resultados de uso de memória:"
)
add_table(
    ["Recurso", "Uso"],
    [
        ["RAM", "6,9% (22.664 de 327.680 bytes)"],
        ["Flash", "23,3% (305.357 de 1.310.720 bytes)"],
        ["Placa / Framework", "esp32dev / Arduino (espressif32 @ 6.x)"],
    ],
    [5, 10.7],
)
add_body(
    "A correspondência entre a seção [env:esp32dev] do platformio.ini e o caminho dos binários informado "
    "no wokwi.toml está correta, eliminando o erro comum de \"Firmware not found\" ao iniciar a simulação "
    "no Wokwi."
)

# --- 2.1 Verificacao de execucao em simulacao ---
add_heading("2.1 Verificação de Execução em Simulação (Wokwi)")
add_body(
    "Após o build bem-sucedido, o simulador Wokwi foi iniciado dentro do VS Code (comando Wokwi: Start "
    "Simulator, a partir do diagram.json) carregando o firmware gerado. O circuito virtual (ESP32, LCD "
    "16x2 I2C, sensor DHT22, potenciômetro de solo, relé, LEDs e buzzer) foi exibido e executado sem "
    "erros de inicialização, confirmando a correspondência entre o wokwi.toml e o ambiente "
    "[env:esp32dev]. Esta verificação evidencia que o desafio foi efetivamente implementado e "
    "simulado, e não apenas compilado."
)

# --- 3. Conformidade ---
add_heading("3. Conformidade com os Requisitos do Desafio")
add_table(
    ["Requisito", "Situação", "Observação"],
    [
        ["Estrutura de arquivos obrigatória (platformio.ini, wokwi.toml, diagram.json, src/main.cpp)",
         "Atendido", "Todos presentes e corretamente referenciados entre si."],
        ["Hardware virtual (ESP32, LCD 16x2 I2C, DHT11/22, potenciômetro de solo)",
         "Atendido", "Ligações no diagram.json compatíveis com o mapa de pinos do firmware."],
        ["Leitura periódica (2s) sem bloqueio por delay()",
         "Atendido", "Temporização via millis(); delay() usado apenas uma vez, na inicialização."],
        ["Exibição no LCD e telemetria via Serial (115200 baud)",
         "Atendido", "Mensagens formatadas e legíveis em ambos os canais."],
        ["Mínimo de 2 melhorias/módulos adicionais",
         "Atendido (2 implementadas)",
         "Irrigação automática com histerese; alarme visual/sonoro com interrupção externa e debounce."],
        ["README.md com instruções de uso",
         "Atendido", "Documento completo: pré-requisitos, passo a passo, tabela de testes, troubleshooting."],
        ["Relatório técnico anexado",
         "Atendido", "PDF em formato ABNT presente na pasta docs/."],
        ["Repositório público no GitHub",
         "Atendido", "Repositório acessível para clonagem e avaliação."],
    ],
    [8.2, 3, 4.5],
)

# --- 4. Analise tecnica ---
add_heading("4. Análise Técnica do Código e das Melhorias")
doc.add_paragraph().add_run("Pontos fortes:").bold = True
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
for item in pontos_fortes:
    add_bullet(item)

doc.add_paragraph()
doc.add_paragraph().add_run("Pontos de atenção sugeridos para a arguição técnica:").bold = True
pontos_atencao = [
    "As datas registradas no histórico de commits do Git (outubro/novembro de 2026) merecem confirmação "
    "do aluno, podendo refletir apenas a data/hora do sistema operacional da máquina utilizada.",
    "Não há tratamento de erro para falha de inicialização do LCD (endereço I2C incorreto), situação "
    "pouco provável em simulação, mas relevante em hardware real.",
    "Das quatro sugestões de melhoria apresentadas no desafio, apenas duas foram exploradas (irrigação e "
    "alarme); sensor de luminosidade (LDR) e conectividade MQTT/Wi-Fi não foram implementados — não é "
    "exigido, mas representaria um diferencial adicional.",
]
for item in pontos_atencao:
    add_bullet(item)

# --- 5. Estimativa de pontuacao ---
add_heading("5. Estimativa de Pontuação (Rubrica Oficial do Desafio)")
tabela_rubrica = add_table(
    ["Item de Avaliação", "Pontuação Máxima", "Estimativa"],
    [
        ["Configuração do Ambiente e Projeto Base", "1,0", "1,0"],
        ["Inovação, Melhorias e Novos Módulos", "1,0", "1,0"],
        ["Relatório Técnico e Repositório GitHub", "0,5", "0,5"],
        ["Apresentação Prática e Domínio Técnico", "0,5", "A confirmar na arguição"],
        ["Total Estimado", "3,0", "2,5 (+ até 0,5 na apresentação)"],
    ],
    [8.5, 3.6, 3.6],
)
# Destaca a ultima linha (total) em negrito
last_row = tabela_rubrica.rows[-1]
for cell in last_row.cells:
    for p in cell.paragraphs:
        for r in p.runs:
            r.bold = True
    set_cell_shading(cell, "D9E2F3")

# --- 6. Conclusao ---
add_heading("6. Conclusão")
add_body(
    "O projeto apresentado pelo aluno Wellington Koga é tecnicamente viável e atende integralmente aos "
    "requisitos obrigatórios do desafio \"Estação de Monitoramento de Jardim Inteligente\". A compilação "
    "do firmware foi validada sem erros, a estrutura de arquivos está correta, e as duas melhorias "
    "implementadas (irrigação automática com histerese e alarme visual/sonoro com interrupção) demonstram "
    "um nível técnico consistente, acima da simples reprodução do guia base. A documentação (README e "
    "relatório técnico em PDF) está completa e organizada. Resta apenas a confirmação do item relativo à "
    "apresentação prática e arguição técnica para o fechamento da pontuação final."
)

doc.add_paragraph()
rodape = doc.add_paragraph()
rodape.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
r = rodape.add_run(
    "Relatório gerado a partir de análise técnica automatizada do repositório público do aluno, com "
    "validação de compilação real via PlatformIO, para fins de anexação aos autos da pasta do aluno."
)
r.italic = True
r.font.size = Pt(8.5)
r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)

doc.save(OUT_PATH)
print("DOCX gerado em:", OUT_PATH)

# Desafio_jardim_inteligente-COMP

Estação de monitoramento de jardim inteligente com ESP32, PlatformIO e Wokwi.
O DHT22 mede temperatura e umidade do ar; um potenciômetro simula a umidade
do solo. O LCD I2C 16x2 exibe as leituras, o estado da irrigação e do alarme.
A Serial transmite os dados a 115200 baud a cada 2,5 segundos.

## Conexões

Todas as alimentações e terras são compartilhadas no diagrama.

| Componente | ESP32 |
| --- | --- |
| DHT22 SDA | GPIO 4 |
| Potenciômetro SIG | GPIO 34 (ADC) |
| LCD SDA / SCL | GPIO 21 / 22 |
| Relé IN | GPIO 26 |
| LED de alarme (com resistor de 220 Ω) | GPIO 27 |
| Buzzer | GPIO 25 |

O LCD usa endereço I2C `0x27`. O relé simulado é acionado em nível baixo:
seus contatos COM/NO representam a saída de controle da bomba, que não está
conectada no diagrama.

## Executar no VS Code

1. Instale as extensões PlatformIO IDE e Wokwi Simulator e abra esta pasta.
2. Execute **PlatformIO: Build**. O PlatformIO instalará a plataforma e as
   bibliotecas declaradas em `platformio.ini`.
3. Abra `diagram.json` e execute **Wokwi: Start Simulator**. A configuração
   `wokwi.toml` aponta para o firmware gerado.
4. Clique no DHT22 para alterar temperatura e umidade do ar; gire o
   potenciômetro para variar a umidade do solo de 0% a 100%. Observe o LCD,
   o relé, o LED, o buzzer e o monitor serial do Wokwi.

Alternativamente, compile com `pio run` e use `pio device monitor -b 115200`
para acompanhar um ESP32 conectado.

## Comportamento

- Solo abaixo de 30% liga a irrigação; a partir de 45% ela desliga. Entre esses
  limites, mantém o estado anterior para evitar acionamentos repetidos.
- O alarme visual e sonoro ativa com solo em 20% ou menos, temperatura em
  5 °C ou menos ou 35 °C ou mais, ou umidade do ar em 20% ou menos ou 90% ou
  mais. Os limites são exemplos ajustáveis no firmware.
- Uma leitura inválida do DHT22 ativa o alarme e desliga a irrigação. O LCD
  mostra `Erro DHT22` e a Serial informa `erro` nas leituras do ar.
- No LCD, `T` é temperatura, `U` umidade do ar, `S` umidade do solo,
  `B` é o estado da bomba e `!` indica alarme.

O potenciômetro é apenas uma simulação, não um sensor de solo calibrado.
Para uso real, calibre a conversão do ADC para o sensor escolhido, confirme
a polaridade e alimentação do relé e utilize um circuito de potência isolado,
fonte adequada e proteções para a bomba. O protótipo não detecta falhas do
sensor de solo nem limita o tempo de irrigação; não o utilize sem supervisão.

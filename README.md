# Auto Logoff — Agendador de Desligamento

Programa simples para Windows que pergunta em português quanto tempo (em horas) você quer esperar antes de desligar o PC e mostra uma contagem regressiva atualizada no terminal.

Como usar
- Requisitos: Python 3 instalado e no `PATH`.
- Abra o `Explorer` na pasta `Auto Logoff` e dê duplo-clique em `start_shutdown_timer.cmd`, ou rode no CMD/PowerShell:

```powershell
cd "C:\Users\Usuario\Desktop\Auto Logoff"
python .\auto_logoff.py
```

Funcionamento
- O programa pergunta: `Daqui quantas horas você quer desligar o pc?`.
- Aceita valores decimais (ex: `1.5` = 1 hora 30 minutos). Use vírgula ou ponto como separador.
- Mostra uma interface simples no terminal com tempo restante e barra de progresso atualizada a cada segundo.
- Quando o tempo se esgota, o script executa o comando de desligamento do Windows (`shutdown /s /t 0`).
- Para cancelar antes do fim, pressione `Ctrl+C` e confirme com `s` (ou `sim`) para abortar.

Observações
- O comando de desligamento pode requerer permissões dependendo da política do sistema. Se o desligamento não ocorrer, tente executar o CMD como Administrador.
- Se não tiver Python instalado, você pode instalar a partir de https://www.python.org/downloads/ .

Melhorias possíveis
- Adicionar opção para reiniciar em vez de desligar.
- Gerar um executável standalone (pyinstaller) para usuários sem Python.

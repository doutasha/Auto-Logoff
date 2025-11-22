#!/usr/bin/env python3
import time
import subprocess
import sys
import os


def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def format_seconds(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = int(s % 60)
    return f"{h:02d}:{m:02d}:{sec:02d}"


def draw_ui(total_seconds, remaining_seconds):
    cols = 50
    percent = (total_seconds - remaining_seconds) / total_seconds if total_seconds > 0 else 1
    filled = int(percent * cols)
    bar = '[' + '#' * filled + '-' * (cols - filled) + ']'

    clear()
    print('╔' + '═' * 60 + '╗')
    print('║' + ' ' * 60 + '║')
    title = ' Auto Logoff — Agendador de Desligamento '
    print('║' + title.center(60) + '║')
    print('║' + ' ' * 60 + '║')
    print('╠' + '═' * 60 + '╣')
    print('║' + ' ' * 60 + '║')
    print('║ Tempo restante:'.ljust(20) + format_seconds(remaining_seconds).rjust(40) + '║')
    print('║' + ' ' * 60 + '║')
    print('║ Progresso:'.ljust(20) + bar.rjust(40) + '║')
    print('║' + ' ' * 60 + '║')
    print('╚' + '═' * 60 + '╝')
    print()
    print('Pressione Ctrl+C para cancelar o timer.')


def confirm_cancel():
    try:
        resp = input('\nDeseja cancelar o desligamento programado? (s/N): ').strip().lower()
        return resp == 's' or resp == 'sim'
    except Exception:
        return False


def main():
    print('\nBem-vindo ao Auto Logoff!')
    print('Digite o tempo em horas (p.ex. 1.5 para 1 hora e 30 minutos).')

    while True:
        try:
            raw = input('\nDaqui quantas horas você quer desligar o pc? ').strip()
            if not raw:
                print('Por favor, informe um número (ex: 2 ou 0.5).')
                continue
            hours = float(raw.replace(',', '.'))
            if hours < 0:
                print('Informe um número não-negativo.')
                continue
            break
        except ValueError:
            print('Entrada inválida. Use um número como 1, 0.5, 2.25.')

    total_seconds = int(hours * 3600)

    if total_seconds == 0:
        print('\nTempo zero informado. Encerrando sem desligar.')
        return

    # Countdown loop
    try:
        start = time.time()
        end = start + total_seconds
        while True:
            now = time.time()
            remaining = max(0, int(end - now))
            draw_ui(total_seconds, remaining)
            if remaining <= 0:
                break
            time.sleep(1)

        print('\nTempo esgotado — desligando agora.')
        # Execute shutdown command (Windows)
        if os.name == 'nt':
            try:
                subprocess.run(['shutdown', '/s', '/t', '0'], check=False)
            except Exception as e:
                print('Falha ao executar o comando de desligamento:', e)
        else:
            try:
                subprocess.run(['shutdown', '-h', 'now'], check=False)
            except Exception as e:
                print('Falha ao executar o comando de desligamento:', e)

    except KeyboardInterrupt:
        # User requested cancellation
        if confirm_cancel():
            print('\nDesligamento cancelado pelo usuário.')
            # Try to abort any pending shutdown (Windows)
            if os.name == 'nt':
                try:
                    subprocess.run(['shutdown', '/a'], check=False)
                except Exception:
                    pass
        else:
            print('\nContinuando o timer...')
            main()


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print('Ocorreu um erro:', e)
        sys.exit(1)

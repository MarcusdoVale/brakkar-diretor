# -*- coding: utf-8 -*-
"""Servidor HTTPS so para a rede de casa, para o celular abrir o Diretor.

O navegador do celular nao libera a camera em http:// comum. Em https:// com
certificado proprio ele reclama uma vez, voce manda continuar, e a camera abre.
"""
import http.server, os, socket, ssl, subprocess, sys

PASTA = os.path.dirname(os.path.abspath(__file__))
PORTA = 8443
CERT, CHAVE = os.path.join(PASTA, 'cert.pem'), os.path.join(PASTA, 'key.pem')


def acha_openssl():
    for c in ('openssl',
              r'C:\Program Files\Git\usr\bin\openssl.exe',
              r'C:\Program Files (x86)\Git\usr\bin\openssl.exe'):
        try:
            subprocess.run([c, 'version'], capture_output=True, check=True)
            return c
        except Exception:
            pass
    return None


def faz_certificado(ip):
    exe = acha_openssl()
    if not exe:
        print('Nao achei o openssl. Instale o Git para Windows, ou me peca')
        print('para gerar o certificado de novo.')
        return False
    print('Gerando o certificado (uma vez so)...')
    conf = os.path.join(PASTA, '_cert.cnf')
    with open(conf, 'w', encoding='ascii') as f:
        f.write('[req]\ndistinguished_name=d\nx509_extensions=v\nprompt=no\n'
                '[d]\nCN=brakkar-diretor\n'
                '[v]\nsubjectAltName=@a\n[a]\n'
                'IP.1=%s\nIP.2=127.0.0.1\nDNS.1=localhost\n' % ip)
    r = subprocess.run([exe, 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
                        '-keyout', CHAVE, '-out', CERT, '-days', '3650',
                        '-config', conf], capture_output=True)
    try:
        os.remove(conf)
    except Exception:
        pass
    if r.returncode:
        print(r.stderr.decode('utf-8', 'replace'))
        return False
    return True


def meu_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))     # nao manda nada, so escolhe a placa
        return s.getsockname()[0]
    except Exception:
        return '127.0.0.1'
    finally:
        s.close()


class Mao(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=PASTA, **k)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def log_message(self, fmt, *a):
        pass


def main():
    ip = meu_ip()
    if not (os.path.exists(CERT) and os.path.exists(CHAVE)):
        if not faz_certificado(ip):
            input('\nEnter para fechar.')
            return 1
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    try:
        ctx.load_cert_chain(CERT, CHAVE)
    except Exception as e:
        print('Certificado invalido (%s). Apague cert.pem e key.pem e rode de novo.' % e)
        input('\nEnter para fechar.')
        return 1
    srv = http.server.ThreadingHTTPServer(('0.0.0.0', PORTA), Mao)
    srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
    url = 'https://%s:%d/' % (ip, PORTA)
    print('')
    print('  ================================================')
    print('   DIRETOR DE REELS - BRAKKAR MOTORS')
    print('  ================================================')
    print('')
    print('   No celular, no mesmo wi-fi, abra:')
    print('')
    print('      %s' % url)
    print('')
    print('   O navegador vai avisar que o site nao e seguro.')
    print('   E o certificado proprio deste PC: va em Avancado')
    print('   e continue. Depois libere a camera.')
    print('')
    print('   No Chrome: menu > Adicionar a tela inicial,')
    print('   e ele vira um app de tela cheia.')
    print('')
    print('   Deixe esta janela aberta enquanto filma.')
    print('   Para parar: feche a janela ou aperte Ctrl+C.')
    print('')
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print('\nParado.')
    return 0


if __name__ == '__main__':
    sys.exit(main())

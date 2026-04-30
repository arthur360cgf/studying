import subprocess;
import time;
import datetime;
import os;
import sys;


urlAlvo = input("Digite a URL alvo (ex: http://google.com): ")
intervalo = int(input("Digite o intervalo entre as leituras (em segundos): "))
quantidade = int(input("Quantas instâncias de servidor Python deseja subir? "))
portaInicial = 8000

with open("index.html", "w") as f:
  f.write("Servidor ligado!")

instancias = []
for i in range(quantidade):
  porta = portaInicial + i
  script=["python3", "-m", "http.server", str(porta)]
  processo= subprocess.Popen(
    script,
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
  )
  instancias.append(processo)
  print(f"[+] Servidor subindo na porta: {porta}")

print(f"\n[*] Iniciando monitoramento de: {urlAlvo}")
print(f"[*] Intervalo: {time} segundos. Pressione Ctrl+C para parar.\n")

try:
    while True:
        
        hora_atual = datetime.datetime.now().strftime("%H:%M:%S")        
        resultado = subprocess.run(
            ["curl", "-Is", "-L", urlAlvo], 
            capture_output=True, 
            text=True
        )
        if resultado.returncode == 0:   
            status = resultado.stdout.splitlines()[0]
            print(f"[{hora_atual}] Requisição enviada: {status}")
        else:
            print(f"[{hora_atual}] Erro ao executar curl: {resultado.stderr}")
        time.sleep(intervalo)

#usei IA
except KeyboardInterrupt:
    print("\n\n[!] Interrompendo... Fechando servidores.")
    for p in instancias:
        p.terminate() # Envia o sinal de fechar para cada servidor
    
    # Opcional: remover o index.html criado
    if os.path.exists("index.html"):
        os.remove("index.html")
        
    print("[+] Tudo limpo. Saindo.")
    sys.exit(0)
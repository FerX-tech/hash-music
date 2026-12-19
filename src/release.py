# Sube la versión de parche (1.0.0 -> 1.0.1) y compila.
import subprocess
a,b,c=map(int,open('VERSION').read().strip().split('.'))
v=f'{a}.{b}.{c+1}';open('VERSION','w').write(v+'\n');print('versión',v)
subprocess.run(['python3','build.py'],check=True)

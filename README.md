# SpaceVex

Shooter espacial pixel art (estilo Space Impact / STG de 16 bits, agora com acabamento HD de 32 bits): 7 planetas, 7 chefões com pontos fracos, 3 naves (Phantom, Inferno e a skin Solarius Prime), 4 dificuldades, loja de moedas, continue e salvamento automático.

## Novidades da versão 2.0
- Renderização em alta resolução (800x450) com sprites em versão HD (Scale2x + luz e relevo), bloom, vinheta e brilho dinâmico nos tiros e explosões
- Chefões com movimento natural: molas nas peças, squash e stretch, antecipação antes de atirar, recuo ao levar dano, peças que caem ao serem destruídas, hit-stop e câmera lenta na morte
- Áudio novo: reverb, delay, sidechain, supersaw, bateria sintetizada, um tema musical por planeta, tema do título e efeitos de tiro diferentes para cada arma
- HUD e ícones novos (vidro, gradientes e brilho), drops circulares com ícone por arma
- Opção Gráficos: Alto ou Leve (para celulares mais fracos)

## Jogar no navegador
Abra `www/index.html` ou rode `npx serve www` e acesse o endereço mostrado. Também funciona como PWA (tela cheia, offline) quando publicado em HTTPS (por exemplo, GitHub Pages apontando para a pasta `www`).

## APK Android (GitHub Actions)
1. Faça push deste projeto no repositório `spaceVex`.
2. Abra a aba **Actions** > **Build APK Android** > **Run workflow** (ou dê push na `main`).
3. Ao terminar, baixe o arquivo `SpaceVex-apk` em **Artifacts** e instale o `app-debug.apk` no celular (permita instalar de fontes desconhecidas).
4. Para publicar em Releases, crie uma tag, por exemplo `git tag v2.0.0 && git push --tags`.

O workflow gera o projeto Android com o Capacitor, ajusta tela cheia e paisagem (`scripts/patch-android.py`), cria os ícones a partir de `assets/` e compila com Gradle.

### Compilar no seu computador
```bash
npm install
npx cap add android
python3 scripts/patch-android.py
npx capacitor-assets generate --android --iconBackgroundColor '#0a0628' --splashBackgroundColor '#05051a'
npx cap sync android
cd android && ./gradlew assembleDebug
```
O APK fica em `android/app/build/outputs/apk/debug/app-debug.apk`. Requer Node 20 e JDK 17.

## Controles
- Celular: joystick fixo à esquerda, tiro automático, botão da bomba à direita (aparece quando você pega a bomba).
- Teclado: setas ou WASD para mover, `P` pausa, `M` silencia.

## Estrutura
```
www/            jogo (index.html único com imagens e áudio sintetizado), manifest e service worker
assets/         ícone e splash usados pelo @capacitor/assets
scripts/        ajustes do projeto Android
.github/        workflow que compila o APK
```

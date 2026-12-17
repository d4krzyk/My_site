// testy strony (npm test): budowa w out/ musi już istnieć (npm run build); serwer plików startuje sam
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  timeout: 60_000,
  retries: process.env.CI ? 1 : 0,
  workers: process.env.CI ? 2 : undefined,
  reporter: process.env.CI ? [['list'], ['github']] : 'list',
  use: {
    baseURL: 'http://localhost:4173',
    trace: 'off',
    // wideo i WebGL w trybie bez okna
    launchOptions: { args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] },
  },
  projects: [
    { name: 'komputer', use: { viewport: { width: 1366, height: 860 } } },
    { name: 'telefon', use: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } },
  ],
  webServer: { command: 'node tests/serve.mjs', url: 'http://localhost:4173/', reuseExistingServer: !process.env.CI },
});

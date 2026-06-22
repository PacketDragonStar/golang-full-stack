import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["src/.vuepress/__tests__/**/*.test.ts"],
  },
});

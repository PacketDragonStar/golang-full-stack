import { describe, it, expect, vi } from "vitest";

vi.mock("vuepress-theme-hope", () => ({
  navbar: (config: unknown) => config,
}));

import navbar from "../navbar.js";

describe("navbar configuration", () => {
  it("exports a valid navbar array", () => {
    expect(navbar).toBeDefined();
    expect(Array.isArray(navbar)).toBe(true);
  });

  it("starts with the home route", () => {
    expect(navbar[0]).toBe("/");
  });

  it("contains all major navigation sections", () => {
    const texts = navbar
      .filter((item): item is Record<string, unknown> => typeof item === "object" && item !== null)
      .map((item) => item.text);
    expect(texts).toContain("训练营");
    expect(texts).toContain("计算机基础");
    expect(texts).toContain("架构");
    expect(texts).toContain("中间件");
    expect(texts).toContain("Golang");
  });

  it("训练营 has correct children", () => {
    const section = navbar.find(
      (item): item is Record<string, unknown> =>
        typeof item === "object" && item !== null && (item as Record<string, unknown>).text === "训练营"
    ) as Record<string, unknown>;
    expect(section).toBeDefined();
    expect(section.prefix).toBe("/训练营/");
    const children = section.children as Array<Record<string, unknown>>;
    expect(children.length).toBeGreaterThanOrEqual(2);
    const childTexts = children.map((c) => c.text);
    expect(childTexts).toContain("介绍");
    expect(childTexts).toContain("入营须知");
  });

  it("中间件 section lists expected middleware", () => {
    const section = navbar.find(
      (item): item is Record<string, unknown> =>
        typeof item === "object" && item !== null && (item as Record<string, unknown>).text === "中间件"
    ) as Record<string, unknown>;
    expect(section).toBeDefined();
    const children = section.children as Array<Record<string, unknown>>;
    const childTexts = children.map((c) => c.text);
    expect(childTexts).toContain("ES");
    expect(childTexts).toContain("Kafka");
    expect(childTexts).toContain("Mysql");
    expect(childTexts).toContain("Redis");
    expect(childTexts).toContain("Nginx");
    expect(childTexts).toContain("RabbitMQ");
    expect(childTexts).toContain("RocketMQ");
    expect(childTexts).toContain("Hadoop");
    expect(childTexts).toContain("Mongodb");
    expect(childTexts).toContain("ClickHouse");
    expect(childTexts).toContain("Memcached");
  });

  it("Golang section has expected children", () => {
    const section = navbar.find(
      (item): item is Record<string, unknown> =>
        typeof item === "object" && item !== null && (item as Record<string, unknown>).text === "Golang"
    ) as Record<string, unknown>;
    expect(section).toBeDefined();
    expect(section.prefix).toBe("/golang/");
    const children = section.children as Array<Record<string, unknown>>;
    const childTexts = children.map((c) => c.text);
    expect(childTexts).toContain("学习路线");
    expect(childTexts).toContain("常用包大全");
    expect(childTexts).toContain("核心知识点");
    expect(childTexts).toContain("基础面试题");
    expect(childTexts).toContain("进阶面试题");
  });

  it("external links have valid URLs", () => {
    const blog = navbar.find(
      (item): item is Record<string, unknown> =>
        typeof item === "object" && item !== null && (item as Record<string, unknown>).text === "blog"
    ) as Record<string, unknown>;
    expect(blog).toBeDefined();
    expect(blog.link).toBe("https://xiaobaidebug.top/");

    const sitemap = navbar.find(
      (item): item is Record<string, unknown> =>
        typeof item === "object" && item !== null && (item as Record<string, unknown>).text === "sitemap"
    ) as Record<string, unknown>;
    expect(sitemap).toBeDefined();
    expect(sitemap.link).toBe("https://golangguide.top/sitemap.xml");
  });

  it("all navigation items with children have icon and prefix", () => {
    for (const item of navbar) {
      if (typeof item === "object" && item !== null) {
        const obj = item as Record<string, unknown>;
        if (obj.children) {
          expect(obj).toHaveProperty("icon");
          expect(obj).toHaveProperty("prefix");
        }
      }
    }
  });
});

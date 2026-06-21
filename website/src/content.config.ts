/**
 * Astro Content Collections 配置
 * 定义知识库文章集合
 */

import { defineCollection, z } from 'astro:content';

const articles = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    category: z.string(),
    reviewer: z.string().optional(),
    reviewerCredential: z.string().optional(),
  }),
});

export const collections = { articles };

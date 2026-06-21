/**
 * 知识库分类体系 — 7 个分类
 * 与 Q&A 共用同一套分类
 */

import type { Category } from '../types';

export const knowledgeCategories: Category[] = [
  {
    id: 'all',
    label: '全部',
    slug: 'all',
    count: 7,
  },
  {
    id: 'body',
    label: '身体康复',
    slug: 'body',
    count: 1,
  },
  {
    id: 'pregnancy',
    label: '孕产健康',
    slug: 'pregnancy',
    count: 1,
  },
  {
    id: 'training',
    label: '训练认知',
    slug: 'training',
    count: 2,
  },
  {
    id: 'course',
    label: '课程选择',
    slug: 'course',
    count: 1,
  },
  {
    id: 'credential',
    label: '专业认证',
    slug: 'credential',
    count: 1,
  },
  {
    id: 'equipment',
    label: '器械相关',
    slug: 'equipment',
    count: 1,
  },
];

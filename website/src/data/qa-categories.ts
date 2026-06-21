/**
 * Q&A 分类体系 — 7 个分类
 * 与知识库共用同一套分类
 */

import type { QACategory } from '../types';

export const qaCategories: QACategory[] = [
  {
    id: 'all',
    label: '全部',
    slug: 'all',
    count: 26,
  },
  {
    id: 'body',
    label: '身体康复',
    slug: 'body',
    count: 8,
  },
  {
    id: 'pregnancy',
    label: '孕产健康',
    slug: 'pregnancy',
    count: 4,
  },
  {
    id: 'training',
    label: '训练认知',
    slug: 'training',
    count: 4,
  },
  {
    id: 'course',
    label: '课程选择',
    slug: 'course',
    count: 4,
  },
  {
    id: 'credential',
    label: '专业认证',
    slug: 'credential',
    count: 3,
  },
  {
    id: 'equipment',
    label: '器械相关',
    slug: 'equipment',
    count: 3,
  },
];

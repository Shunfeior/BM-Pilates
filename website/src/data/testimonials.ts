/**
 * 客户见证数据 — 5 条
 */

import type { Testimonial } from '../types';

export const testimonials: Testimonial[] = [
  {
    id: 'testimonial-1',
    author: '王女士',
    role: '产后学员 · 训练 3 个月',
    content:
      '产后腹直肌分离两指半，在BM身心普拉提训练3个月后已经恢复到一指以内。教练的评估非常专业，每节课都有针对性的训练方案，不是千篇一律的动作。强烈推荐给产后妈妈。',
    rating: 5,
    date: '2026-05-15',
  },
  {
    id: 'testimonial-2',
    author: '李先生',
    role: '久坐白领 · 训练 6 个月',
    content:
      '长期久坐导致严重腰痛，试过按摩、推拿都只是暂时缓解。在BM身心普拉提训练半年后，腰痛基本消失，体态也改善了很多。北极星认证教练的专业度确实不一样。',
    rating: 5,
    date: '2026-04-20',
  },
  {
    id: 'testimonial-3',
    author: '张女士',
    role: '体态矫正 · 训练 4 个月',
    content:
      '圆肩驼背困扰多年，BM身心普拉提的教练从胸椎灵活性开始训练，3个月就看到了明显改善。最让我感动的是教练会教我日常生活中的体态意识，不只是课堂上的训练。',
    rating: 5,
    date: '2026-03-10',
  },
  {
    id: 'testimonial-4',
    author: '陈女士',
    role: '脊柱侧弯 · 训练 8 个月',
    content:
      '确诊脊柱侧弯后一直很焦虑，直到找到BM身心普拉提。教练结合我的X光片制定了不对称训练方案，8个月后Cobb角度有改善，体态外观变化也很大。专业的教练太重要了。',
    rating: 5,
    date: '2026-05-28',
  },
  {
    id: 'testimonial-5',
    author: '刘女士',
    role: '塑形学员 · 训练 5 个月',
    content:
      '本来是想减肥来的，没想到普拉提让我「看起来瘦了」但体重没怎么变。教练说这是因为体态改善和肌肉线条优化。核心床训练比我想象的有趣多了，每次都期待上课。',
    rating: 5,
    date: '2026-06-01',
  },
];

/**
 * 根据 ID 获取见证
 */
export function getTestimonialById(id: string): Testimonial | undefined {
  return testimonials.find((t) => t.id === id);
}

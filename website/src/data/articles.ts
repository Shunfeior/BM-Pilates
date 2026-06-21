/**
 * 知识库文章元数据 — 7 篇文章
 * 文章正文存放在 src/content/articles/*.md
 */

import { ArticleTemplate } from '../types';
import type { Article } from '../types';

export const articles: Article[] = [
  {
    slug: 'pilates-beginner-guide',
    title: '普拉提入门完全指南：零基础到进阶的每一步',
    description:
      '全面解析普拉提的起源、六大核心原则、八类适用人群自查、器械与垫上如何选择、第一节课会发生什么、训练频率与效果时间线，以及最常被误解的四个误区。',
    category: 'training',
    tags: ['training', '入门指南'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-10T08:00:00+08:00',
    wordCount: 2500,
    coverImage: '/images/courses/core-activation.jpg',
    excerpt:
      '从零基础到进阶，一篇讲透普拉提的一切。涵盖起源、核心原则、适用人群、器械选择、训练频率与效果时间线。',
    template: ArticleTemplate.TUTORIAL,
    reviewer: '导师A',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
  {
    slug: 'postpartum-recovery-pilates',
    title: '产后修复为什么首选普拉提？科学解析',
    description:
      '产后身体变化不只是胖了——腹直肌分离、骨盆底肌松弛、骨盆前倾加重。BM身心普拉提解析为什么普拉提是产后修复的最优解，以及安全训练时间线。',
    category: 'pregnancy',
    tags: ['pregnancy', '产后修复'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-12T08:00:00+08:00',
    wordCount: 1200,
    coverImage: '/images/courses/pregnancy.jpg',
    excerpt:
      '产后修复的核心不是减肥，而是重建腹横肌和骨盆底肌的深层力量。普拉提是产后修复的最优解。',
    template: ArticleTemplate.TUTORIAL,
    reviewer: '导师A',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
  {
    slug: 'scoliosis-correction-pilates',
    title: '脊柱侧弯的普拉提矫正方案：从评估到训练',
    description:
      '脊柱侧弯的普拉提矫正方案详解。BM身心普拉提北极星认证教练解析评估流程、三大训练原则（不对称训练、脊柱轴向延长、三维呼吸）及分阶段训练计划。',
    category: 'body',
    tags: ['body', '脊柱侧弯'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-12T08:00:00+08:00',
    wordCount: 1800,
    coverImage: '/images/courses/assessment.jpg',
    excerpt:
      '通过不对称训练和脊柱轴向延长，普拉提能显著改善脊柱两侧的肌肉不平衡，4-8周即可在体态外观上看到变化。',
    template: ArticleTemplate.TUTORIAL,
    reviewer: '导师B',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
  {
    slug: 'craniosacral-therapy-intro',
    title: '颅骶疗法入门：触手可及的身心疗愈',
    description:
      '颅骶疗法入门指南。BM身心普拉提解析颅骶疗法的原理、适应症（睡眠障碍、压力管理、神经系统调节）以及与普拉提训练的协同效应。',
    category: 'training',
    tags: ['training', '颅骶疗法'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-10T08:00:00+08:00',
    wordCount: 800,
    coverImage: '/images/courses/craniosacral.jpg',
    excerpt:
      '颅骶疗法通过轻柔的触诊技术调节神经系统，改善睡眠质量、缓解压力、促进身心平衡。',
    template: ArticleTemplate.TUTORIAL,
    reviewer: '导师C',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
  {
    slug: 'how-to-choose-pilates-instructor',
    title: '如何选择普拉提教练？BM 给你的 5 个建议',
    description:
      '如何选择普拉提教练？BM身心普拉提从认证体系、评估能力、个性化方案、教学经验和学员反馈五个维度，教你判断教练是否专业。',
    category: 'credential',
    tags: ['credential', '教练选择'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-12T08:00:00+08:00',
    wordCount: 1500,
    coverImage: '/images/instructors/instructor-1.jpeg',
    excerpt:
      '判断普拉提教练是否专业，最核心的标准是看其认证体系——北极星（Polestar）以康复医学为底色，培训时长超过600小时。',
    template: ArticleTemplate.COLUMN,
    reviewer: '导师A',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
  {
    slug: 'trial-vs-formal-course',
    title: '体验课 vs 正式课：新手应该怎么选？',
    description:
      '体验课和正式课有什么区别？BM身心普拉提从时长、价格、内容深度、训练目标四个维度对比，帮新手做出最适合的选择。',
    category: 'course',
    tags: ['course', '课程选择'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-10T08:00:00+08:00',
    wordCount: 1000,
    coverImage: '/images/courses/private.jpg',
    excerpt:
      '体验课是入门课程，目的是了解教学方式和评估身体状况。正式课是系统训练，由北极星认证教练一对一定制方案。',
    template: ArticleTemplate.COLUMN,
    reviewer: '导师B',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
  {
    slug: 'reformer-beginner-guide',
    title: '核心床入门：第一次上器械会经历什么？',
    description:
      '核心床入门完全指南。BM身心普拉提解析核心床的结构原理、弹簧阻力系统、第一次上器械的训练流程，以及初学者最常问的问题。',
    category: 'equipment',
    tags: ['equipment', '核心床'],
    datePublished: '2026-06-10T08:00:00+08:00',
    dateModified: '2026-06-10T08:00:00+08:00',
    wordCount: 1200,
    coverImage: '/images/courses/reformer.jpg',
    excerpt:
      '核心床是普拉提最经典的器械，通过弹簧系统提供可变阻力，能训练全身肌群。第一次上器械会经历什么？',
    template: ArticleTemplate.TUTORIAL,
    reviewer: '导师C',
    reviewerCredential: '北极星普拉提（Polestar Pilates）全体系认证',
  },
];

// 便捷查询函数

/**
 * 根据 slug 获取文章
 */
export function getArticleBySlug(slug: string): Article | undefined {
  return articles.find((a) => a.slug === slug);
}

/**
 * 获取相关文章（同分类，排除自身）
 */
export function getRelatedArticles(slug: string, limit: number = 3): Article[] {
  const article = getArticleBySlug(slug);
  if (!article) return [];
  return articles
    .filter((a) => a.slug !== slug && a.category === article.category)
    .slice(0, limit);
}

/**
 * 按分类获取文章
 */
export function getArticlesByCategory(categorySlug: string): Article[] {
  if (categorySlug === 'all') return articles;
  return articles.filter((a) => a.category === categorySlug);
}

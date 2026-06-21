/**
 * 课程数据 — 9门课程（3体验课 + 6正式课）
 * 价格精确匹配 PRD 课程体系表
 */

import { CourseType } from '../types';
import type { Course } from '../types';

export const courses: Course[] = [
  // ===== 体验课 =====
  {
    id: 'assessment',
    type: CourseType.TRIAL,
    name: '全身动静态评估',
    salePrice: 49,
    regularPrice: 169,
    durationMin: 20,
    category: '体态普拉提',
    image: '/images/courses/assessment.jpg',
    description:
      '通过全身动静态评估，精准识别体态问题，制定个性化训练方案。适合首次到店、想了解自身身体状况的客户。',
    suitableFor: ['体态矫正需求者', '首次到店体验', '想了解自身身体状况'],
  },
  {
    id: 'trial-private',
    type: CourseType.TRIAL,
    name: '入门私教课（塑形/体态）',
    salePrice: 250,
    regularPrice: 585,
    durationMin: 60,
    category: '器械普拉提',
    image: '/images/courses/private.jpg',
    description:
      '一对一私教体验课，包含核心床基础训练，由北极星认证教练全程指导，感受专业普拉提教学的精准与安全。',
    suitableFor: ['普拉提初学者', '塑形需求', '体态改善'],
  },
  {
    id: 'trial-small-group',
    type: CourseType.TRIAL,
    name: '大器械普拉提体验（闺蜜小班）',
    salePrice: 158,
    regularPrice: 298,
    durationMin: 70,
    category: '器械普拉提',
    image: '/images/courses/reformer.jpg',
    description:
      '2-3人小班体验课，和朋友一起感受大器械普拉提的魅力。适合想结伴训练、互相鼓励的学员。',
    suitableFor: ['闺蜜结伴', '小班社交', '器械初体验'],
  },

  // ===== 正式课 =====
  {
    id: 'posture-shaping',
    type: CourseType.FORMAL,
    name: '体态塑形（2节）',
    salePrice: 398,
    regularPrice: 2392,
    durationMin: 60,
    category: '体态/塑形',
    image: '/images/courses/core-activation.jpg',
    description:
      '两节连上体态塑形课，通过系统性训练改善体态、塑造身体线条。含体态评估和个性化方案制定。',
    suitableFor: ['体态改善', '身体塑形', '系统性训练'],
  },
  {
    id: 'scoliosis-youth',
    type: CourseType.FORMAL,
    name: '脊柱侧弯/青少年塑形',
    salePrice: 258,
    regularPrice: 600,
    durationMin: 60,
    category: '体态普拉提',
    image: '/images/courses/assessment.jpg',
    description:
      '针对脊柱侧弯和青少年体态问题的专业训练，通过不对称训练和脊柱轴向延长改善脊柱两侧肌肉不平衡。',
    suitableFor: ['脊柱侧弯', '青少年体态', '体态矫正'],
  },
  {
    id: 'prenatal-pilates',
    type: CourseType.FORMAL,
    name: '孕期普拉提',
    salePrice: 268,
    regularPrice: 658,
    durationMin: 60,
    category: '孕产普拉提',
    image: '/images/courses/pregnancy.jpg',
    description:
      '专为孕期女性设计的普拉提课程，强化骨盆底肌和核心稳定性，帮助孕期保持良好体态和顺利分娩。',
    suitableFor: ['孕期女性', '骨盆底肌训练', '孕期体态管理'],
  },
  {
    id: 'postpartum-rehab',
    type: CourseType.FORMAL,
    name: '产后/复健/运动辅导',
    salePrice: 258,
    regularPrice: 680,
    durationMin: 60,
    category: '康复普拉提',
    image: '/images/courses/rehabilitation.jpg',
    description:
      '产后修复与运动康复课程，包含腹直肌分离检测与修复、骨盆底肌重建、运动损伤康复等内容。',
    suitableFor: ['产后修复', '运动康复', '腹直肌分离'],
  },
  {
    id: 'visceral-fascia',
    type: CourseType.FORMAL,
    name: '内脏筋膜手法课',
    salePrice: 350,
    regularPrice: 800,
    durationMin: 60,
    category: '康复普拉提',
    image: '/images/courses/visceral-fascia.jpg',
    description:
      '内脏筋膜手法课程，通过专业的筋膜松解技术改善内脏功能、缓解慢性疼痛、促进身体自我修复。',
    suitableFor: ['慢性疼痛', '内脏功能调理', '筋膜松解'],
  },
  {
    id: 'craniosacral',
    type: CourseType.FORMAL,
    name: '睡眠/压力/神经调节（颅骶）',
    salePrice: 350,
    regularPrice: 1000,
    durationMin: 60,
    category: '康复普拉提',
    image: '/images/courses/craniosacral.jpg',
    description:
      '颅骶疗法课程，通过轻柔的触诊技术调节神经系统，改善睡眠质量、缓解压力、促进身心平衡。',
    suitableFor: ['睡眠障碍', '压力管理', '神经调节'],
  },
];

// 便捷查询函数
export const trialCourses: Course[] = courses.filter(
  (c) => c.type === CourseType.TRIAL
);

export const formalCourses: Course[] = courses.filter(
  (c) => c.type === CourseType.FORMAL
);

/**
 * 根据 ID 获取课程
 */
export function getCourseById(id: string): Course | undefined {
  return courses.find((c) => c.id === id);
}

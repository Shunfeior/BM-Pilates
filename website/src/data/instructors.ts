/**
 * 导师数据 — 3 位导师
 * 认证以北极星（Polestar Pilates）认证为主
 */

import type { Instructor } from '../types';

export const instructors: Instructor[] = [
  {
    id: 'instructor-1',
    name: '导师A',
    title: '北极星认证普拉提导师',
    credentials: [
      '北极星普拉提（Polestar Pilates）全体系认证',
      '产后修复专项认证',
      '内脏筋膜手法认证',
    ],
    specialties: ['体态矫正', '产后修复', '脊柱侧弯', '核心训练'],
    bio: 'BM身心普拉提创始导师，持有北极星全体系认证，培训时长超过600小时。擅长从病理学和生物力学视角评估学员身体状况，制定个性化康复训练方案。专注帮助产后女性重建核心力量、改善体态问题人群恢复骨骼排列。',
    image: '/images/instructors/instructor-1.jpeg',
    imagePortrait: '/images/instructors/instructor-1-portrait.jpeg',
  },
  {
    id: 'instructor-2',
    name: '导师B',
    title: '北极星认证普拉提导师',
    credentials: [
      '北极星普拉提（Polestar Pilates）全体系认证',
      '运动康复专项认证',
      '颅骶疗法认证',
    ],
    specialties: ['运动康复', '脊柱健康', '颈肩腰痛', '神经调节'],
    bio: 'BM身心普拉提资深导师，持有北极星全体系认证及颅骶疗法认证。擅长处理慢性疼痛和神经系统调节问题，将临床推理融入普拉提教学，从根源解决学员的身体功能障碍。',
    image: '/images/instructors/instructor-2.jpeg',
    imagePortrait: '/images/instructors/instructor-2-portrait.jpg',
  },
  {
    id: 'instructor-3',
    name: '导师C',
    title: '北极星认证普拉提导师',
    credentials: [
      '北极星普拉提（Polestar Pilates）全体系认证',
      '器械普拉提专项认证',
      '孕产普拉提认证',
    ],
    specialties: ['器械训练', '孕期普拉提', '塑形', '核心床入门'],
    bio: 'BM身心普拉提导师，持有北极星全体系认证及孕产普拉提专项认证。精通核心床等大器械训练，擅长为初学者设计安全有效的入门方案，帮助学员在精准的弹簧阻力下重建发力模式。',
    image: '/images/instructors/instructor-3.jpeg',
    imagePortrait: '/images/instructors/instructor-3-portrait.jpeg',
  },
];

/**
 * 根据 ID 获取导师
 */
export function getInstructorById(id: string): Instructor | undefined {
  return instructors.find((i) => i.id === id);
}

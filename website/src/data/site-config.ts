/**
 * 站点配置 — 导航栏、联系方式、社交媒体链接
 */

import type { SiteConfig } from '../types';

export const siteConfig: SiteConfig = {
  siteName: 'BM Pilates',
  siteUrl: 'https://bm-pilates.com',
  description:
    'BM身心普拉提位于深圳，以北极星（Polestar Pilates）全体系认证教练为核心的高端普拉提工作室。专注体态矫正、产后修复和运动康复，提供一对一私教和精品小班课程。',

  contact: {
    phone: '400-888-0000',
    wechatId: 'BM-Pilates',
    wechatQrCode: '/images/icons/wechat.svg',
    address: '深圳市南山区工业八路豪方悠然居B座7楼704',
    subway: '地铁四海站J口',
  },

  nav: [
    { label: '课程', href: '/courses' },
    { label: '导师', href: '/#instructors' },
    { label: '客户见证', href: '/#testimonials' },
    { label: 'Q&A', href: '/qa' },
    { label: '知识库', href: '/knowledge' },
  ],

  socials: [
    {
      platform: 'wechat',
      label: '微信',
      url: '#',
      icon: '/images/icons/wechat.svg',
    },
    {
      platform: 'xiaohongshu',
      label: '小红书',
      url: '#',
      icon: '/images/icons/xiaohongshu.svg',
    },
    {
      platform: 'douyin',
      label: '抖音',
      url: '#',
      icon: '/images/icons/douyin.svg',
    },
    {
      platform: 'meituan',
      label: '大众点评',
      url: '#',
      icon: '/images/icons/meituan.svg',
    },
    {
      platform: 'wechat-channels',
      label: '视频号',
      url: '#',
      icon: '/images/icons/wechat-channels.svg',
    },
  ],
};

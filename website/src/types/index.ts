/**
 * BM身心普拉提官网 — TypeScript 类型定义
 * 所有数据结构的单一来源，确保类型安全
 */

// ===== 枚举 =====

export enum CourseType {
  TRIAL = 'trial',
  FORMAL = 'formal',
}

export enum ArticleTemplate {
  TUTORIAL = 'tutorial',
  COLUMN = 'column',
}

// ===== 站点配置 =====

export interface NavItem {
  label: string;
  href: string;
  external?: boolean;
}

export interface SocialLink {
  platform: string;
  label: string;
  url: string;
  icon: string;
}

export interface ContactInfo {
  phone: string;
  wechatId: string;
  wechatQrCode: string;
  address: string;
  subway: string;
}

export interface SiteConfig {
  siteName: string;
  siteUrl: string;
  description: string;
  contact: ContactInfo;
  nav: NavItem[];
  socials: SocialLink[];
}

// ===== 课程 =====

export interface Course {
  id: string;
  type: CourseType;
  name: string;
  salePrice: number;
  regularPrice: number;
  durationMin: number;
  category: string;
  image: string;
  description: string;
  suitableFor: string[];
}

// ===== Q&A =====

export interface QAItem {
  id: string;
  question: string;
  answer: string;
  tags: string[];
  anchor: string;
  featured: boolean;
}

export interface QACategory {
  id: string;
  label: string;
  slug: string;
  count: number;
}

// ===== 知识库文章 =====

export interface Article {
  slug: string;
  title: string;
  description: string;
  category: string;
  tags: string[];
  datePublished: string;
  dateModified: string;
  wordCount: number;
  coverImage: string;
  excerpt: string;
  template: ArticleTemplate;
  reviewer: string;
  reviewerCredential: string;
}

export interface ArticleTocItem {
  id: string;
  text: string;
  level: number;
}

export interface ArticleContent {
  slug: string;
  body: string;
  headings: ArticleTocItem[];
}

// ===== 导师 =====

export interface Instructor {
  id: string;
  name: string;
  title: string;
  credentials: string[];
  specialties: string[];
  bio: string;
  image: string;
  imagePortrait: string;
}

// ===== 客户见证 =====

export interface Testimonial {
  id: string;
  author: string;
  role: string;
  content: string;
  rating: number;
  date: string;
}

// ===== 分类体系（Q&A 和知识库共用） =====

export interface Category {
  id: string;
  label: string;
  slug: string;
  count: number;
}

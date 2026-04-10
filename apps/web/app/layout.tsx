import "./globals.css";
import Link from "next/link";
import type { ReactNode } from "react";

const navItems = [
  { href: "/market", label: "市场状态" },
  { href: "/data-tasks", label: "数据任务" },
  { href: "/rules", label: "规则配置" },
  { href: "/diagnosis", label: "诊断解释" },
  { href: "/annotations", label: "人工标注" },
  { href: "/themes", label: "题材" },
  { href: "/watchlist", label: "观察池" },
];

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="zh-CN">
      <body>
        <div className="shell">
          <aside className="sidebar">
            <div className="brand">Codex Mind</div>
            <nav className="nav">
              {navItems.map((item) => (
                <Link href={item.href} key={item.href}>
                  {item.label}
                </Link>
              ))}
            </nav>
          </aside>
          <main className="content">{children}</main>
        </div>
      </body>
    </html>
  );
}


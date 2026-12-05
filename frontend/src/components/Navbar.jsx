
import { useState } from "react";
import {
  Search,
  ShoppingBag,
  Menu,
  X,
  ArrowUpRight
} from "lucide-react";

export default function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);

  const links = [
    { name: "Home", href: "#home" },
    { name: "Explore", href: "#explore" },
    { name: "Categories", href: "#categories" },
    { name: "About", href: "#about" },
  ];

  return (
    <header className="sticky top-0 z-50 w-full border-b border-stone-200 bg-white/95 backdrop-blur-md">
      <nav className="mx-auto flex max-w-[1440px] items-center justify-between px-6 py-5 lg:px-12">

        {/* Logo */}
        <a href="#home" className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-stone-900 text-white font-serif text-xl">
            S
          </div>

          <div>
            <h1 className="text-lg font-semibold tracking-[0.12em] text-stone-900">
              STREET TO SHOP
            </h1>
            <p className="text-[9px] tracking-[0.3em] text-stone-500">
              DISCOVER YOUR STYLE
            </p>
          </div>
        </a>

        {/* Desktop Navigation */}
        <div className="hidden items-center gap-9 md:flex">
          {links.map((link) => (
            <a
              key={link.name}
              href={link.href}
              className="text-sm font-medium text-stone-600 transition hover:text-black"
            >
              {link.name}
            </a>
          ))}
        </div>

        {/* Right Actions */}
        <div className="flex items-center gap-4">
          <button
            aria-label="Search"
            className="hidden rounded-full p-2 transition hover:bg-stone-100 sm:block"
          >
            <Search size={19} strokeWidth={1.7} />
          </button>

          <button
            aria-label="Shopping bag"
            className="hidden rounded-full p-2 transition hover:bg-stone-100 sm:block"
          >
            <ShoppingBag size={19} strokeWidth={1.7} />
          </button>

          <a
            href="#explore"
            className="hidden items-center gap-2 rounded-full bg-stone-900 px-5 py-3 text-xs font-semibold tracking-wide text-white transition hover:bg-stone-700 sm:flex"
          >
            START SEARCH
            <ArrowUpRight size={15} />
          </a>

          {/* Mobile Menu Button */}
          <button
            onClick={() => setMenuOpen(!menuOpen)}
            className="rounded-full p-2 hover:bg-stone-100 md:hidden"
            aria-label="Toggle navigation"
            aria-expanded={menuOpen}
          >
            {menuOpen ? <X size={22} /> : <Menu size={22} />}
          </button>
        </div>
      </nav>

      {/* Mobile Navigation */}
      {menuOpen && (
        <div className="border-t border-stone-200 bg-white px-6 py-5 md:hidden">
          <div className="flex flex-col gap-5">
            {links.map((link) => (
              <a
                key={link.name}
                href={link.href}
                onClick={() => setMenuOpen(false)}
                className="text-sm font-medium text-stone-700"
              >
                {link.name}
              </a>
            ))}
          </div>
        </div>
      )}
    </header>
  );
}

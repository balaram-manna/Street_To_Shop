
import {
  ArrowUpRight,
  Code2,
  Mail,
  ArrowRight,
} from "lucide-react";

export default function Footer() {
  return (
    <footer className="bg-[#211F1C] px-6 pb-8 pt-16 text-white lg:px-16">
      <div className="mx-auto max-w-7xl">

        {/* Top Footer */}
        <div className="grid gap-12 border-b border-white/15 pb-14 md:grid-cols-2 lg:grid-cols-4">

          {/* Brand */}
          <div className="lg:col-span-2">
            <a href="#home" className="inline-flex items-center gap-3">
              <div className="flex h-11 w-11 items-center justify-center rounded-full bg-white font-serif text-xl text-stone-900">
                S
              </div>

              <div>
                <h2 className="text-lg font-semibold tracking-[0.12em]">
                  STREET TO SHOP
                </h2>

                <p className="text-[9px] tracking-[0.3em] text-white/50">
                  DISCOVER YOUR STYLE
                </p>
              </div>
            </a>

            <p className="mt-7 max-w-sm text-sm leading-7 text-white/55">
              Discover fashion through intelligent visual search.
              Find visually similar clothing, footwear and wearable
              accessories using machine learning.
            </p>

            <a
              href="#explore"
              className="mt-7 inline-flex items-center gap-3 rounded-full bg-white px-6 py-3 text-xs font-semibold text-stone-900 transition hover:bg-[#C19A75]"
            >
              START DISCOVERING
              <ArrowRight size={15} />
            </a>
          </div>

          {/* Navigation */}
          <div>
            <h3 className="mb-7 text-xs font-semibold tracking-[0.2em] text-[#C19A75]">
              EXPLORE
            </h3>

            <div className="flex flex-col gap-4 text-sm text-white/60">
              <a href="#home" className="transition hover:text-white">
                Home
              </a>

              <a href="#explore" className="transition hover:text-white">
                Visual Search
              </a>

              <a href="#categories" className="transition hover:text-white">
                Categories
              </a>

              <a href="#about" className="transition hover:text-white">
                About Us
              </a>
            </div>
          </div>

          {/* Categories */}
          <div>
            <h3 className="mb-7 text-xs font-semibold tracking-[0.2em] text-[#C19A75]">
              CATEGORIES
            </h3>

            <div className="flex flex-col gap-4 text-sm text-white/60">
              <a href="#explore" className="transition hover:text-white">
                Clothing
              </a>

              <a href="#explore" className="transition hover:text-white">
                Footwear
              </a>

              <a href="#explore" className="transition hover:text-white">
                Socks
              </a>

              <a href="#explore" className="transition hover:text-white">
                Gloves
              </a>

              <a href="#explore" className="transition hover:text-white">
                Caps & Hats
              </a>

              <a href="#explore" className="transition hover:text-white">
                Jewellery
              </a>
            </div>
          </div>

        </div>

        {/* Bottom Footer */}
        <div className="flex flex-col justify-between gap-6 pt-8 sm:flex-row sm:items-center">

          <div>
            <p className="text-xs text-white/50">
              © {new Date().getFullYear()} Street to Shop.
              All rights reserved.
            </p>

            <p className="mt-2 text-[10px] tracking-wide text-white/35">
              A MACHINE LEARNING RESEARCH PROJECT
            </p>
          </div>

          <div className="flex items-center gap-5">

            <a
              href="mailto:street2shop@example.com"
              aria-label="Email"
              className="text-white/60 transition hover:text-white"
            >
              <Mail size={19} />
            </a>

            <a
              href="https://github.com"
              target="_blank"
              rel="noreferrer"
              aria-label="GitHub"
              className="text-white/60 transition hover:text-white"
            >
              <Code2 size={19} />
            </a>

            <a
              href="#home"
              aria-label="Back to top"
              className="rounded-full border border-white/20 p-3 transition hover:bg-white hover:text-stone-900"
            >
              <ArrowUpRight size={18} />
            </a>

          </div>
        </div>

      </div>
    </footer>
  );
}

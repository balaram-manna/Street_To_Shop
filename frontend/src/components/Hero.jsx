
import { ArrowRight, Search, Sparkles } from "lucide-react";
import { motion } from "framer-motion";

export default function Hero() {
  return (
    <section className="relative overflow-hidden bg-[#F8F7F4]">
      <div className="mx-auto grid min-h-[650px] max-w-[1440px] items-center gap-12 px-6 py-16 lg:grid-cols-2 lg:px-16 lg:py-20">

        {/* Left Content */}
        <motion.div
          initial={{ opacity: 0, x: -35 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.8 }}
          className="z-10 max-w-xl"
        >
          <div className="mb-8 inline-flex items-center gap-2 rounded-full border border-stone-300 bg-white px-4 py-2">
            <Sparkles size={14} className="text-[#A47750]" />
            <span className="text-[10px] font-semibold tracking-[0.2em] text-stone-600">
              THE FUTURE OF FASHION DISCOVERY
            </span>
          </div>

          <h1 className="font-serif text-5xl leading-[1.12] tracking-tight text-[#24211F] sm:text-6xl lg:text-7xl">
            See it.
            <br />
            <span className="font-light italic text-[#A47750]">
              Find it.
            </span>
            <br />
            Wear it.
          </h1>

          <p className="mt-7 max-w-md text-base leading-8 text-stone-500">
            Discover fashion beyond the ordinary. Upload any
            street-style photograph and let intelligent visual
            search find similar clothing, footwear and accessories.
          </p>

          <div className="mt-9 flex flex-wrap gap-4">

            <a
              href="#explore"
              className="group inline-flex items-center gap-3 rounded-full bg-[#25211E] px-7 py-4 text-sm font-medium text-white transition hover:bg-[#A47750]"
            >
              Explore Fashion
              <ArrowRight
                size={17}
                className="transition group-hover:translate-x-1"
              />
            </a>

            <a
              href="#visual-search"
              className="inline-flex items-center gap-3 rounded-full border border-stone-300 bg-white px-7 py-4 text-sm font-medium text-stone-800 transition hover:border-stone-900"
            >
              <Search size={17} />
              Visual Search
            </a>

          </div>

          <div className="mt-14 flex gap-10 border-t border-stone-300 pt-7">

            <div>
              <p className="font-serif text-2xl text-stone-900">
                01
              </p>
              <p className="mt-1 text-[10px] tracking-widest text-stone-500">
                UPLOAD IMAGE
              </p>
            </div>

            <div>
              <p className="font-serif text-2xl text-stone-900">
                02
              </p>
              <p className="mt-1 text-[10px] tracking-widest text-stone-500">
                FIND MATCHES
              </p>
            </div>

            <div>
              <p className="font-serif text-2xl text-stone-900">
                03
              </p>
              <p className="mt-1 text-[10px] tracking-widest text-stone-500">
                DISCOVER STYLE
              </p>
            </div>

          </div>
        </motion.div>

        {/* Right Fashion Image */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 1 }}
          className="relative mx-auto w-full max-w-[520px]"
        >

          <div className="absolute -right-5 -top-5 h-full w-full rounded-t-[220px] border border-[#D9C9B8]" />

          <div className="relative h-[480px] overflow-hidden rounded-t-[220px] bg-stone-200 sm:h-[580px]">

            <img
              src="https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=1000&q=85"
              alt="Contemporary street fashion style"
              className="h-full w-full object-cover object-center"
            />

            <div className="absolute inset-0 bg-gradient-to-t from-black/30 via-transparent to-transparent" />

            <div className="absolute bottom-7 left-7 text-white">
              <p className="text-[10px] tracking-[0.3em]">
                FASHION WITHOUT LIMITS
              </p>
              <p className="mt-2 font-serif text-3xl italic">
                Your style, discovered.
              </p>
            </div>

          </div>

          <div className="absolute -bottom-5 -left-5 rounded-2xl border border-stone-200 bg-white p-4 shadow-xl">
            <div className="flex items-center gap-3">
              <div className="rounded-full bg-[#F3EAE0] p-3">
                <Sparkles size={20} className="text-[#A47750]" />
              </div>
              <div>
                <p className="text-xs font-semibold text-stone-900">
                  AI-powered discovery
                </p>
                <p className="mt-1 text-[10px] text-stone-500">
                  Search fashion visually
                </p>
              </div>
            </div>
          </div>

        </motion.div>
      </div>
    </section>
  );
}

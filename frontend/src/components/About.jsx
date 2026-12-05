
import { motion } from "framer-motion";
import {
  Upload,
  ScanSearch,
  ShoppingBag,
  Sparkles,
  ArrowRight
} from "lucide-react";

const steps = [
  {
    number: "01",
    icon: Upload,
    title: "Upload",
    description:
      "Upload a photograph containing the clothing or wearable item you want to discover."
  },
  {
    number: "02",
    icon: ScanSearch,
    title: "Analyze",
    description:
      "Our machine learning pipeline extracts visual features and compares image embeddings."
  },
  {
    number: "03",
    icon: ShoppingBag,
    title: "Discover",
    description:
      "Explore visually similar fashion products retrieved from the catalogue."
  }
];

export default function About() {
  return (
    <section
      id="about"
      className="bg-white px-6 py-24 lg:px-16"
    >
      <div className="mx-auto max-w-7xl">

        {/* Introduction */}
        <div className="grid items-center gap-14 lg:grid-cols-2">

          <motion.div
            initial={{ opacity: 0, x: -25 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
          >
            <p className="mb-5 text-[10px] font-semibold tracking-[0.25em] text-[#A47750]">
              ABOUT STREET TO SHOP
            </p>

            <h2 className="font-serif text-4xl leading-tight text-stone-900 sm:text-5xl">
              Fashion discovery,
              <br />
              <span className="italic text-[#A47750]">
                reimagined.
              </span>
            </h2>

            <p className="mt-7 text-sm leading-8 text-stone-500">
              Street to Shop is a machine-learning-based visual
              fashion retrieval research project designed to
              connect real-world fashion inspiration with
              visually similar catalogue products.
            </p>

            <p className="mt-4 text-sm leading-8 text-stone-500">
              The system explores computer vision and image
              embeddings to retrieve clothing, footwear and
              wearable accessories from uploaded photographs.
            </p>

            <a
              href="#visual-search"
              className="mt-8 inline-flex items-center gap-3 rounded-full bg-stone-900 px-7 py-4 text-xs font-semibold tracking-wide text-white transition hover:bg-[#A47750]"
            >
              TRY VISUAL SEARCH
              <ArrowRight size={16} />
            </a>
          </motion.div>

          {/* Information Card */}
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.7 }}
            className="relative overflow-hidden rounded-3xl bg-[#F5EFE8] p-9 sm:p-12"
          >
            <div className="absolute -right-16 -top-16 h-64 w-64 rounded-full border border-[#D9C9B8]" />

            <div className="relative">
              <div className="mb-10 inline-flex rounded-full bg-white p-4">
                <Sparkles size={28} className="text-[#A47750]" />
              </div>

              <h3 className="font-serif text-3xl leading-snug text-stone-900">
                From a street look
                <br />
                to a fashion discovery.
              </h3>

              <p className="mt-5 text-sm leading-7 text-stone-600">
                Discover visually similar fashion items without
                needing to know their product names or descriptions.
              </p>

              <div className="mt-12 border-t border-[#D9C9B8] pt-6">
                <p className="text-[10px] font-semibold tracking-[0.2em] text-stone-500">
                  RESEARCH FOCUS
                </p>
                <p className="mt-3 font-serif text-xl text-stone-900">
                  Cross-domain visual image retrieval
                </p>
              </div>
            </div>
          </motion.div>

        </div>

        {/* How It Works */}
        <div className="mt-28">

          <div className="mb-14 text-center">
            <p className="mb-4 text-[10px] font-semibold tracking-[0.25em] text-[#A47750]">
              SIMPLE BY DESIGN
            </p>

            <h3 className="font-serif text-4xl text-stone-900">
              How it works.
            </h3>
          </div>

          <div className="grid gap-8 md:grid-cols-3">

            {steps.map((step, index) => {
              const Icon = step.icon;

              return (
                <motion.div
                  key={step.number}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{
                    duration: 0.5,
                    delay: index * 0.15
                  }}
                  className="border-t border-stone-200 pt-8"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-serif text-3xl text-[#A47750]">
                      {step.number}
                    </span>

                    <div className="rounded-full bg-[#F5EFE8] p-4">
                      <Icon
                        size={22}
                        strokeWidth={1.5}
                        className="text-stone-800"
                      />
                    </div>
                  </div>

                  <h4 className="mt-8 font-serif text-2xl text-stone-900">
                    {step.title}
                  </h4>

                  <p className="mt-4 text-sm leading-7 text-stone-500">
                    {step.description}
                  </p>
                </motion.div>
              );
            })}

          </div>
        </div>

      </div>
    </section>
  );
}

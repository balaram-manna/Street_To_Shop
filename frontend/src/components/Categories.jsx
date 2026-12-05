
import { ArrowUpRight } from "lucide-react";
import { motion } from "framer-motion";

const categories = [
  {
    name: "Clothing",
    description: "Everyday essentials & statement wear",
    count: "01",
    image:
      "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=800&q=85",
  },
  {
    name: "Footwear",
    description: "Sneakers, heels & everyday shoes",
    count: "02",
    image:
      "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&q=85",
  },
  {
    name: "Socks",
    description: "Comfort meets personal style",
    count: "03",
    image:
      "https://images.unsplash.com/photo-1586350977771-b3b0abd50c82?w=800&q=85",
  },
  {
    name: "Gloves",
    description: "Functional fashion accessories",
    count: "04",
    image:
      "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=800&q=85",
  },
  {
    name: "Caps & Hats",
    description: "The perfect finishing touch",
    count: "05",
    image:
      "https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=800&q=85",
  },
  {
    name: "Jewellery",
    description: "Details that make a statement",
    count: "06",
    image:
      "https://images.unsplash.com/photo-1611652022419-a9419f74343d?w=800&q=85",
  },
];

export default function Categories() {
  return (
    <section
      id="categories"
      className="bg-[#F8F7F4] px-6 py-24 lg:px-16"
    >
      <div className="mx-auto max-w-7xl">

        {/* Section Heading */}
        <div className="mb-12 flex flex-col justify-between gap-6 md:flex-row md:items-end">

          <div>
            <p className="mb-4 text-[10px] font-semibold tracking-[0.25em] text-[#A47750]">
              EXPLORE YOUR STYLE
            </p>

            <h2 className="font-serif text-4xl text-stone-900 sm:text-5xl">
              Discover by category.
            </h2>

            <p className="mt-4 max-w-lg text-sm leading-7 text-stone-500">
              From everyday essentials to the finishing details,
              explore fashion across every category.
            </p>
          </div>

          <a
            href="#visual-search"
            className="inline-flex w-fit items-center gap-2 text-sm font-semibold text-stone-800 transition hover:text-[#A47750]"
          >
            Explore everything
            <ArrowUpRight size={17} />
          </a>
        </div>

        {/* Category Grid */}
        <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">

          {categories.map((category, index) => (
            <motion.a
              key={category.name}
              href="#visual-search"
              initial={{ opacity: 0, y: 25 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: index * 0.08 }}
              className="group relative block h-[380px] overflow-hidden rounded-2xl bg-stone-200"
            >

              {/* Category Image */}
              <img
                src={category.image}
                alt={category.name}
                loading="lazy"
                className="h-full w-full object-cover transition duration-700 group-hover:scale-110"
              />

              {/* Image Overlay */}
              <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-black/10 to-transparent" />

              {/* Category Number */}
              <span className="absolute right-6 top-6 text-xs tracking-widest text-white/80">
                {category.count}
              </span>

              {/* Category Information */}
              <div className="absolute bottom-0 left-0 w-full p-7 text-white">

                <h3 className="font-serif text-3xl">
                  {category.name}
                </h3>

                <p className="mt-2 text-xs text-white/75">
                  {category.description}
                </p>

                <div className="mt-5 flex items-center justify-between border-t border-white/30 pt-4">

                  <span className="text-[10px] font-semibold tracking-[0.2em]">
                    DISCOVER NOW
                  </span>

                  <span className="rounded-full border border-white/50 p-2 transition group-hover:bg-white group-hover:text-black">
                    <ArrowUpRight size={17} />
                  </span>

                </div>
              </div>

            </motion.a>
          ))}

        </div>
      </div>
    </section>
  );
}

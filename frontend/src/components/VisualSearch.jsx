
import { useRef, useState, useEffect } from "react";
import {
  Upload,
  Image as ImageIcon,
  X,
  Search,
  Sparkles,
  Loader2,
  AlertCircle,
  RefreshCw
} from "lucide-react";
import { motion } from "framer-motion";

import { searchFashionImages } from "../services/api";

export default function VisualSearch() {

  const [image, setImage] = useState(null);
  const [topK, setTopK] = useState("5");
  const [dragging, setDragging] = useState(false);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState([]);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);

  const fileInputRef = useRef(null);

  // Clean up preview URL when component unmounts
  useEffect(() => {
    return () => {
      if (image?.preview) {
        URL.revokeObjectURL(image.preview);
      }
    };
  }, [image]);

  // Handle uploaded image
  const handleFile = (file) => {

    if (!file) return;

    const allowedTypes = [
      "image/jpeg",
      "image/png",
      "image/webp"
    ];

    if (!allowedTypes.includes(file.type)) {
      setError("Please upload a JPG, PNG or WEBP image.");
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setError("Image size must be below 10 MB.");
      return;
    }

    setImage({
      file,
      preview: URL.createObjectURL(file)
    });

    setResults([]);
    setError("");
    setSearched(false);
  };

  // Remove uploaded image
  const removeImage = () => {

    setImage(null);
    setResults([]);
    setError("");
    setSearched(false);

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };

  // Search similar fashion images
  const handleSearch = async () => {

    if (!image) {
      setError("Please upload an image first.");
      return;
    }

    try {

      setLoading(true);
      setError("");
      setResults([]);
      setSearched(false);

      const data = await searchFashionImages(
        image.file,
        Number(topK)
      );

      setResults(data.results || []);
      setSearched(true);

    } catch (err) {

      setError(
        err.message || "Something went wrong during image search."
      );

    } finally {

      setLoading(false);

    }
  };

  return (

    <section
      id="visual-search"
      className="bg-white px-6 py-24 lg:px-16"
    >

      <div className="mx-auto max-w-6xl">

        {/* Heading */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="mx-auto mb-14 max-w-2xl text-center"
        >

          <div className="mb-5 inline-flex items-center gap-2 rounded-full bg-[#F5EFE8] px-4 py-2">

            <Sparkles size={15} className="text-[#A47750]" />

            <span className="text-[10px] font-semibold tracking-[0.2em] text-stone-600">
              INTELLIGENT FASHION SEARCH
            </span>

          </div>

          <h2 className="font-serif text-4xl text-stone-900 sm:text-5xl">
            Found a look you love?
          </h2>

          <p className="mt-5 text-sm leading-7 text-stone-500 sm:text-base">
            Upload a photograph and discover visually similar
            clothing, footwear and fashion accessories.
          </p>

        </motion.div>


        {/* Upload Area */}
        <div className="mx-auto max-w-4xl rounded-3xl border border-stone-200 bg-[#FAF9F7] p-5 shadow-sm sm:p-9">

          <div
            onDragOver={(e) => {
              e.preventDefault();
              setDragging(true);
            }}

            onDragLeave={() => setDragging(false)}

            onDrop={(e) => {
              e.preventDefault();
              setDragging(false);
              handleFile(e.dataTransfer.files[0]);
            }}

            onClick={() => {
              if (!image && !loading) {
                fileInputRef.current?.click();
              }
            }}

            className={`relative flex min-h-[300px] flex-col items-center justify-center overflow-hidden rounded-2xl border-2 border-dashed transition ${
              dragging
                ? "border-[#A47750] bg-[#F5EFE8]"
                : "border-stone-300 bg-white hover:border-[#A47750]"
            } ${!image && !loading ? "cursor-pointer" : ""}`}
          >

            {image ? (

              <>

                <img
                  src={image.preview}
                  alt="Uploaded fashion preview"
                  className="max-h-[380px] w-full object-contain p-5"
                />

                <button
                  type="button"
                  onClick={(e) => {
                    e.stopPropagation();
                    removeImage();
                  }}
                  aria-label="Remove image"
                  disabled={loading}
                  className="absolute right-4 top-4 rounded-full bg-stone-900 p-2 text-white transition hover:bg-red-600 disabled:opacity-50"
                >
                  <X size={18} />
                </button>

                <p className="mb-4 max-w-[90%] truncate text-xs text-stone-500">
                  {image.file.name}
                </p>

              </>

            ) : (

              <>

                <div className="mb-6 rounded-full bg-[#F5EFE8] p-6">
                  <Upload
                    size={32}
                    strokeWidth={1.5}
                    className="text-[#A47750]"
                  />
                </div>

                <h3 className="font-serif text-2xl text-stone-900">
                  Drop your image here
                </h3>

                <p className="mt-3 text-sm text-stone-500">
                  or click to browse your device
                </p>

                <span className="mt-5 rounded-full bg-stone-100 px-4 py-2 text-[10px] tracking-widest text-stone-500">
                  JPG · PNG · WEBP · MAX 10 MB
                </span>

              </>

            )}

            <input
              ref={fileInputRef}
              type="file"
              accept="image/jpeg,image/png,image/webp"
              className="hidden"
              onChange={(e) => {
                handleFile(e.target.files[0]);
                e.target.value = "";
              }}
            />

          </div>


          {/* Search Options */}
          <div className="mt-8">

            <label className="mb-3 block text-xs font-semibold tracking-wide text-stone-700">
              NUMBER OF RESULTS
            </label>

            <select
              value={topK}
              onChange={(e) => setTopK(e.target.value)}
              disabled={loading}
              className="w-full rounded-xl border border-stone-200 bg-white px-4 py-4 text-sm text-stone-700 outline-none focus:border-[#A47750] disabled:opacity-50"
            >

              <option value="5">Top 5 matches</option>
              <option value="10">Top 10 matches</option>
              <option value="20">Top 20 matches</option>

            </select>

          </div>


          {/* Search Button */}
          <button
            type="button"
            onClick={handleSearch}
            disabled={!image || loading}
            className="mt-8 flex w-full items-center justify-center gap-3 rounded-full bg-[#25211E] py-5 text-sm font-semibold tracking-wide text-white transition hover:bg-[#A47750] disabled:cursor-not-allowed disabled:opacity-50"
          >

            {loading ? (
              <>
                <Loader2 size={19} className="animate-spin" />
                ANALYSING YOUR IMAGE...
              </>
            ) : (
              <>
                <Search size={19} />
                FIND SIMILAR FASHION
              </>
            )}

          </button>


          {/* Error Message */}
          {error && (

            <div className="mt-6 flex items-start gap-3 rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">

              <AlertCircle size={19} className="mt-0.5 shrink-0" />

              <p>{error}</p>

            </div>

          )}


          <p className="mt-5 text-center text-xs text-stone-400">
            Your uploaded image is used for visual search.
            No account is required for the demo.
          </p>

        </div>


        {/* Search Results */}
        {searched && (

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-16"
          >

            <div className="mb-8 flex flex-wrap items-center justify-between gap-4">

              <div>

                <span className="text-xs font-semibold tracking-[0.2em] text-[#A47750]">
                  SEARCH RESULTS
                </span>

                <h3 className="mt-2 font-serif text-3xl text-stone-900">
                  Similar fashion finds
                </h3>

                <p className="mt-2 text-sm text-stone-500">
                  {results.length} matching images found
                </p>

              </div>

              <button
                type="button"
                onClick={handleSearch}
                disabled={loading}
                className="flex items-center gap-2 rounded-full border border-stone-200 px-5 py-3 text-xs font-semibold text-stone-700 transition hover:border-[#A47750] hover:text-[#A47750]"
              >

                <RefreshCw size={15} />
                SEARCH AGAIN

              </button>

            </div>


            {results.length > 0 ? (

              <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">

                {results.map((result, index) => (

                  <motion.div
                    key={result.image_path}
                    initial={{ opacity: 0, y: 15 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: index * 0.08 }}
                    className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm transition hover:-translate-y-1 hover:shadow-lg"
                  >

                    <div className="flex h-64 items-center justify-center bg-[#F8F7F5] p-4">

                      <img
                        src={result.image_url}
                        alt={`Similar fashion result ${index + 1}`}
                        loading="lazy"
                        className="h-full w-full object-contain"
                      />

                    </div>

                    <div className="p-5">

                      <div className="flex items-center justify-between gap-2">

                        <span className="text-xs font-semibold tracking-wide text-stone-800">
                          MATCH #{index + 1}
                        </span>

                        <span className="rounded-full bg-[#F5EFE8] px-3 py-1 text-xs font-semibold text-[#A47750]">
                          {(result.similarity * 100).toFixed(1)}%
                        </span>

                      </div>

                      <p className="mt-3 break-all text-xs text-stone-500">
                        {result.image_path}
                      </p>

                    </div>

                  </motion.div>

                ))}

              </div>

            ) : (

              <div className="rounded-2xl border border-stone-200 bg-[#FAF9F7] p-10 text-center">

                <ImageIcon
                  size={35}
                  className="mx-auto text-stone-400"
                />

                <p className="mt-4 text-sm text-stone-600">
                  No matching images were found.
                </p>

              </div>

            )}

          </motion.div>

        )}

      </div>

    </section>

  );

}

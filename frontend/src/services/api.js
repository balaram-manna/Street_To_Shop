
const API_BASE_URL = "http://127.0.0.1:8000";

// Check whether the backend is running
export const checkBackendHealth = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/health`);

    if (!response.ok) {
      throw new Error("Backend health check failed");
    }

    return await response.json();

  } catch (error) {
    console.error("Backend connection error:", error);
    throw error;
  }
};


// Get the backend homepage information
export const getBackendInfo = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/`);

    if (!response.ok) {
      throw new Error("Could not fetch backend information");
    }

    return await response.json();

  } catch (error) {
    console.error("Backend connection error:", error);
    throw error;
  }
};


// Upload a fashion image and retrieve similar images
export const searchFashionImages = async (imageFile, topK = 5) => {
  try {

    const formData = new FormData();

    formData.append("file", imageFile);

    const response = await fetch(
      `${API_BASE_URL}/api/search?top_k=${topK}`,
      {
        method: "POST",
        body: formData,
      }
    );

    const data = await response.json();

    if (!response.ok) {
      throw new Error(
        data.detail || "Fashion image search failed"
      );
    }

    // Convert relative catalogue URLs into complete URLs
    const results = data.results.map((item) => ({
      ...item,
      image_url: `${API_BASE_URL}${item.image_url}`,
    }));

    return {
      ...data,
      results,
    };

  } catch (error) {
    console.error("Fashion search error:", error);
    throw error;
  }
};

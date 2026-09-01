import { useEffect, useState } from 'react'
import { Swiper, SwiperSlide } from 'swiper/react'
import { Pagination } from 'swiper/modules'
import { testimonials } from '../data/testimonials'
import 'swiper/css'
import 'swiper/css/pagination'

export default function TestimonialSlider() {
  const [mounted, setMounted] = useState(false)

  useEffect(() => {
    setMounted(true)
  }, [])

  if (!mounted) {
    return <div className="testimonial__container container" />
  }

  return (
    <div className="testimonial__container container">
      <Swiper
        className="testimonial__swiper"
        modules={[Pagination]}
        spaceBetween={32}
        grabCursor
        pagination={{ clickable: true, dynamicBullets: true }}
      >
        {testimonials.map((item) => (
          <SwiperSlide key={item.image}>
            <article className="testimonial__card">
              <div className="testimonial__border">
                <img src={item.image} alt={item.name} className="testimonial__img" />
              </div>
              <h2 className="testimonial__name">{item.name}</h2>
              <p className="testimonial__description">{item.description}</p>
            </article>
          </SwiperSlide>
        ))}
      </Swiper>
    </div>
  )
}
